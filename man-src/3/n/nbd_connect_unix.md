---
title: "nbd_connect_unix(3)"
name: "nbd_connect_unix"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connect_unix/"
description: "nbd_connect_unix – connect to NBD server over a Unix domain socket"
---

<p>nbd_connect_unix – connect to NBD server over a Unix domain socket</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_connect_unix (
       struct nbd_handle *h, const char *unixsocket
     );</code></pre><h2>DESCRIPTION</h2>
<p>Connect (synchronously) over the named Unix domain socket (&quot;unixsocket&quot;) to an NBD server running on the same machine.</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but <b>nbd_set_opt_mode</b>(3) can be used for manual control over option negotiation performed before transmission phase.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;unixsocket&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_connect_unix can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_CONNECT_UNIX 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/fetch-first-sector.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to connect to an NBD server
  * and fetch and print the first sector (usually the
  * boot sector or partition table or filesystem
  * superblock).
  *
  * You can test it with nbdkit like this:
  *
  * nbdkit -U - floppy . \
  *   --run './fetch-first-sector $unixsocket'
  *
  * The nbdkit floppy plugin creates an MBR disk so the
  * first sector is the partition table.
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char buf[512];
   FILE *pp;
   if (argc != 2) {
     fprintf (stderr, &quot;%s socket\n&quot;, argv[0]);
     exit (EXIT_FAILURE);
   }
   /* Create the libnbd handle. */
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Connect to the NBD server over a
    * Unix domain socket.
    */
   if (nbd_connect_unix (nbd, argv[1]) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Read the first sector synchronously. */
   if (nbd_pread (nbd, buf, sizeof buf, 0, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Close the libnbd handle. */
   nbd_close (nbd);
   /* Print the first sector. */
   pp = popen (&quot;hexdump -C&quot;, &quot;w&quot;);
   if (pp == NULL) {
     perror (&quot;popen: hexdump&quot;);
     exit (EXIT_FAILURE);
   }
   fwrite (buf, sizeof buf, 1, pp);
   pclose (pp);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_unix</b>(3), <b>nbd_create</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
