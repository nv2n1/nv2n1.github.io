---
title: "nbd_aio_connect_unix(3)"
name: "nbd_aio_connect_unix"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_connect_unix/"
description: "nbd_aio_connect_unix – connect to the NBD server over a Unix domain socket"
---

<p>nbd_aio_connect_unix – connect to the NBD server over a Unix domain socket</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_aio_connect_unix (
       struct nbd_handle *h, const char *unixsocket
     );</code></pre><h2>DESCRIPTION</h2>
<p>Begin connecting to the NBD server over Unix domain socket (&quot;unixsocket&quot;). Parameters behave as documented in <b>nbd_connect_unix</b>(3).</p>
<p>You can check if the connection attempt is still underway by calling <b>nbd_aio_is_connecting</b>(3). If <b>nbd_set_opt_mode</b>(3) is enabled, the connection is ready for manual option negotiation once <b>nbd_aio_is_negotiating</b>(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once <b>nbd_aio_is_ready</b>(3) returns true.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;unixsocket&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_connect_unix can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_AIO_CONNECT_UNIX 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/aio-connect-read.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to use the AIO (asynchronous) low
  * level API to connect to a server and read the disk.
  *
  * Here are a few ways to try this example:
  *
  * nbdkit -U - linuxdisk . \
  *   --run './aio-connect-read $unixsocket'
  *
  * nbdkit -U - floppy . \
  *   --run './aio-connect-read $unixsocket'
  *
  * nbdkit -U - pattern size=1M \
  *   --run './aio-connect-read $unixsocket'
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;stdint.h&gt;
 #include &lt;inttypes.h&gt;
 #include &lt;errno.h&gt;
 #include &lt;assert.h&gt;
 #include &lt;libnbd.h&gt;
 #define NR_SECTORS 32
 #define SECTOR_SIZE 512
 struct data {
   uint64_t offset;
   char sector[SECTOR_SIZE];
 };
 static int
 hexdump (void *user_data, int *error)
 {
   struct data *data = user_data;
   FILE *pp;
   if (*error) {
     errno = *error;
     perror (&quot;failed to read&quot;);
     exit (EXIT_FAILURE);
   }
   printf (&quot;sector at offset 0x%&quot; PRIx64 &quot;:\n&quot;,
           data-&gt;offset);
   pp = popen (&quot;hexdump -C&quot;, &quot;w&quot;);
   if (pp == NULL) {
     perror (&quot;popen: hexdump&quot;);
     exit (EXIT_FAILURE);
   }
   fwrite (data-&gt;sector, SECTOR_SIZE, 1, pp);
   pclose (pp);
   printf (&quot;\n&quot;);
   /* Returning 1 from the callback automatically retires
    * the command.
    */
   return 1;
 }
 static struct data data[NR_SECTORS];
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   size_t i;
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
   /* Connect to the NBD server over a Unix domain socket.
    * This only starts the connection.
    */
   if (nbd_aio_connect_unix (nbd, argv[1]) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* Wait for the connection to complete.  The use of
    * nbd_poll here is only as an example.  You could also
    * integrate this with poll(2), glib or another main
    * loop.  Read libnbd(3) and the source file lib/poll.c.
    */
   while (!nbd_aio_is_ready (nbd)) {
     if (nbd_poll (nbd, -1) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
   }
   assert (nbd_get_size (nbd) &gt;= NR_SECTORS * SECTOR_SIZE);
   /* Issue read commands for the first NR sectors. */
   for (i = 0; i &lt; NR_SECTORS; ++i) {
     data[i].offset = i * SECTOR_SIZE;
     /* The callback (hexdump) is called when the command
      * completes.  The buffer must continue to exist while
      * the command is running.
      */
     if (nbd_aio_pread (nbd, data[i].sector, SECTOR_SIZE,
                        data[i].offset,
                        (nbd_completion_callback) {
                          .callback = hexdump,
                          .user_data = &amp;data[i],
                        }, 0) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
   }
   /* Run the main loop until all the commands have
    * completed and retired.  Again the use of nbd_poll
    * here is only as an example.
    */
   while (nbd_aio_in_flight (nbd) &gt; 0) {
     if (nbd_poll (nbd, -1) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
   }
   /* Close the libnbd handle. */
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_is_connecting</b>(3), <b>nbd_aio_is_negotiating</b>(3), <b>nbd_aio_is_ready</b>(3), <b>nbd_connect_unix</b>(3), <b>nbd_create</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
