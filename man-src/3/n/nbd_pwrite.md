---
title: "nbd_pwrite(3)"
name: "nbd_pwrite"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_pwrite/"
description: "nbd_pwrite – write to the NBD server"
---

<p>nbd_pwrite – write to the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_pwrite (
       struct nbd_handle *h, const void *buf, size_t count,
       uint64_t offset, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue a write command to the NBD server, writing the data in &quot;buf&quot; to the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. NBD can only write all or nothing using this call. The call returns when the command has been acknowledged by the server, or there is an error. Note this will generally return an error if <b>nbd_is_read_only</b>(3) is true.</p>
<p>Note that libnbd defaults to enforcing a maximum write buffer of the lesser of 64MiB or any maximum payload size advertised by the server; attempts to exceed this will generally result in a client-side &quot;ERANGE&quot; error, rather than a server-side disconnection. The actual limit can be learned with <b>nbd_get_block_size</b>(3).</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_FUA&quot; meaning that the server should not return until the data has been committed to permanent storage (if that is supported - some servers cannot do this, see <b>nbd_can_fua</b>(3)). For convenience, unless nbd_set_strict_flags(3) was used to disable &quot;LIBNBD_STRICT_AUTO_FLAG&quot;, libnbd ignores the presence or absence of the flag &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; in &quot;flags&quot;, while correctly using the flag over the wire according to whether extended headers were negotiated.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;buf&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_pwrite can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_PWRITE 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/reads-and-writes.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to do synchronous reads
  * and writes randomly over the first megabyte of an
  * NBD server.  Note this will destroy any existing
  * content on the NBD server.
  *
  * To test it with nbdkit and a RAM disk:
  *
  * nbdkit -U - memory 1M \
  *     --run './simple-reads-and-writes $unixsocket'
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;stdint.h&gt;
 #include &lt;inttypes.h&gt;
 #include &lt;assert.h&gt;
 #include &lt;time.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char buf[512];
   size_t i;
   int64_t exportsize;
   uint64_t offset;
   srand (time (NULL));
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
   /* Get the size of the disk and check
    * it's large enough.
    */
   exportsize = nbd_get_size (nbd);
   if (exportsize == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   assert (exportsize &gt;= sizeof buf);
   /* Check that the server is writable. */
   if (nbd_is_read_only (nbd) == 1) {
     fprintf (stderr, &quot;%s: &quot;
              &quot;error: this NBD export is read-only\n&quot;,
              argv[0]);
     exit (EXIT_FAILURE);
   }
   for (i = 0; i &lt; sizeof buf; ++i)
     buf[i] = rand ();
   /* 1000 writes. */
   for (i = 0; i &lt; 1000; ++i) {
     offset = rand () % (exportsize - sizeof buf);
     if (nbd_pwrite (nbd, buf, sizeof buf,
                     offset, 0) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
   }
   /* 1000 reads and writes. */
   for (i = 0; i &lt; 1000; ++i) {
     offset = rand () % (exportsize - sizeof buf);
     if (nbd_pread (nbd, buf, sizeof buf,
                    offset, 0) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
     offset = rand () % (exportsize - sizeof buf);
     if (nbd_pwrite (nbd, buf, sizeof buf,
                     offset, 0) == -1) {
       fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
       exit (EXIT_FAILURE);
     }
   }
   /* Sends a graceful shutdown to the server. */
   if (nbd_shutdown (nbd, 0) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_pwrite</b>(3), <b>nbd_can_fua</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_is_read_only</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
