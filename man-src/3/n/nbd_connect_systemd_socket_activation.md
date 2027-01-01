---
title: "nbd_connect_systemd_socket_activation(3)"
name: "nbd_connect_systemd_socket_activation"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connect_systemd_socket_activation/"
description: "nbd_connect_systemd_socket_activation – connect using systemd socket activation"
---

<p>nbd_connect_systemd_socket_activation – connect using systemd socket activation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_connect_systemd_socket_activation (
       struct nbd_handle *h, char **argv
     );</code></pre><h2>DESCRIPTION</h2>
<p>Run the command as a subprocess and connect to it using systemd socket activation.</p>
<p>This is especially useful for running <b>qemu-nbd</b>(1) as a subprocess of libnbd, for example to use it to open qcow2 files.</p>
<p>To run nbdkit as a subprocess, this function can be used, or <b>nbd_connect_command</b>(3).</p>
<p>To run <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) as a subprocess, this function cannot be used, you must use <b>nbd_connect_command</b>(3).</p> <h3>Socket activation</h3>
<p>Libnbd will fork the &quot;argv&quot; command and pass an NBD socket to it using special &quot;LISTEN_*&quot; environment variables (as defined by the systemd socket activation protocol).</p>

<pre> ┌─────────┬─────────┐    ┌───────────────┐
 │ program │ libnbd  │    │  qemu-nbd or  │
 │         │         │    │  other server │
 │         │ socket ╍╍╍╍╍╍╍╍▶             │
 └─────────┴─────────┘    └───────────────┘
</pre>
<p>When the NBD handle is closed the server subprocess is killed.</p>
<p><i>Socket name</i></p>
<p>The socket activation protocol lets you optionally give the socket a name. If used, the name is passed to the NBD server using the &quot;LISTEN_FDNAMES&quot; environment variable. To provide a socket name, call <b>nbd_set_socket_activation_name</b>(3) before calling the connect function.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but <b>nbd_set_opt_mode</b>(3) can be used for manual control over option negotiation performed before transmission phase.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;argv&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_connect_systemd_socket_activation can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.2.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CONNECT_SYSTEMD_SOCKET_ACTIVATION 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/open-qcow2.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to use qemu-nbd
  * to open a local qcow2 file.
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;string.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, const char *argv[])
 {
   const char *filename;
   struct nbd_handle *nbd;
   char buf[512];
   FILE *fp;
   if (argc != 2) {
     fprintf (stderr, &quot;open-qcow2 file.qcow2\n&quot;);
     exit (EXIT_FAILURE);
   }
   filename = argv[1];
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Run qemu-nbd as a subprocess using
    * systemd socket activation.
    */
   char *args[] = {
     &quot;qemu-nbd&quot;, &quot;-f&quot;, &quot;qcow2&quot;,
     (char *)filename,
     NULL
   };
   if (nbd_connect_systemd_socket_activation (nbd,
                                              args) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Read the first sector and print it. */
   if (nbd_pread (nbd, buf, sizeof buf, 0, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   fp = popen (&quot;hexdump -C&quot;, &quot;w&quot;);
   if (fp == NULL) {
     perror (&quot;popen: hexdump&quot;);
     exit (EXIT_FAILURE);
   }
   fwrite (buf, sizeof buf, 1, fp);
   pclose (fp);
   /* Close the libnbd handle. */
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_systemd_socket_activation</b>(3), <b>nbd_connect_command</b>(3), <b>nbd_create</b>(3), <b>nbd_get_socket_activation_name</b>(3), <b>nbd_get_subprocess_pid</b>(3), <b>nbd_kill_subprocess</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_socket_activation_name</b>(3), <b>libnbd</b>(3), <b>qemu-nbd</b>(1), http://0pointer.de/blog/projects/socket-activation.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
