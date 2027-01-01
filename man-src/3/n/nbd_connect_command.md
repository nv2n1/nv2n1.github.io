---
title: "nbd_connect_command(3)"
name: "nbd_connect_command"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connect_command/"
description: "nbd_connect_command – connect to NBD server command"
---

<p>nbd_connect_command – connect to NBD server command</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_connect_command (
       struct nbd_handle *h, char **argv
     );</code></pre><h2>DESCRIPTION</h2>
<p>Run the command as a subprocess and connect to it over stdin/stdout. This is for use with NBD servers which can behave like inetd clients, such as <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) using the <i>-s</i>/<i>--single</i> flag, and <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) with port number set to 0.</p>
<p>To run <b>qemu-nbd</b>(1), use <b>nbd_connect_systemd_socket_activation</b>(3) instead.</p> <h3>Subprocess</h3>
<p>Libnbd will fork the &quot;argv&quot; command and pass the NBD socket to it using file descriptors 0 and 1 (stdin/stdout):</p>

<pre> ┌─────────┬─────────┐    ┌────────────────┐
 │ program │ libnbd  │    │   NBD server   │
 │         │         │    │       (argv)   │
 │         │ socket ╍╍╍╍╍╍╍╍▶ stdin/stdout │
 └─────────┴─────────┘    └────────────────┘
</pre>
<p>When the NBD handle is closed the server subprocess is killed.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but <b>nbd_set_opt_mode</b>(3) can be used for manual control over option negotiation performed before transmission phase.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;argv&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_connect_command can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CONNECT_COMMAND 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/connect-command.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to run an NBD server
  * (nbdkit) as a subprocess of libnbd.
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char wbuf[512], rbuf[512];
   size_t i;
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Run nbdkit as a subprocess. */
   char *args[] = {
     &quot;nbdkit&quot;,
     /* You must use ‘-s’ (which tells nbdkit to serve
      * a single connection on stdin/stdout).
      */
     &quot;-s&quot;,
     /* It is recommended to use ‘--exit-with-parent’
      * to ensure nbdkit is always cleaned up even
      * if the main program crashes.
      */
     &quot;--exit-with-parent&quot;,
     /* Use this to enable nbdkit debugging. */
     &quot;-v&quot;,
     /* The nbdkit plugin name - this is a RAM disk. */
     &quot;memory&quot;, &quot;size=1M&quot;,
     /* Use NULL to terminate the arg list. */
     NULL
   };
   if (nbd_connect_command (nbd, args) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Write some random data to the first sector. */
   for (i = 0; i &lt; sizeof wbuf; ++i)
     wbuf[i] = i % 13;
   if (nbd_pwrite (nbd, wbuf, sizeof wbuf, 0, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Read the first sector back. */
   if (nbd_pread (nbd, rbuf, sizeof rbuf, 0, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Close the libnbd handle. */
   nbd_close (nbd);
   /* What was read must be exactly the same as what
    * was written.
    */
   if (memcmp (rbuf, wbuf, sizeof rbuf) != 0) {
     fprintf (stderr, &quot;FAILED: &quot;
              &quot;read data did not match written data\n&quot;);
     exit (EXIT_FAILURE);
   }
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_command</b>(3), <b>nbd_connect_systemd_socket_activation</b>(3), <b>nbd_create</b>(3), <b>nbd_get_subprocess_pid</b>(3), <b>nbd_kill_subprocess</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
