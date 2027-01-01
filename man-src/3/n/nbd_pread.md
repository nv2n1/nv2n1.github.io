---
title: "nbd_pread(3)"
name: "nbd_pread"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_pread/"
description: "nbd_pread – read from the NBD server"
---

<p>nbd_pread – read from the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_pread (
       struct nbd_handle *h, void *buf, size_t count,
       uint64_t offset, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue a read command to the NBD server for the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. NBD can only read all or nothing using this call. The call returns when the data has been read fully into &quot;buf&quot; or there is an error. See also <b>nbd_pread_structured</b>(3), if finer visibility is required into the server's replies, or if you want to use &quot;LIBNBD_CMD_FLAG_DF&quot;.</p>
<p>Note that libnbd currently enforces a maximum read buffer of 64MiB, even if the server would permit a larger buffer in a single transaction; attempts to exceed this will result in an &quot;ERANGE&quot; error. The server may enforce a smaller limit, which can be learned with <b>nbd_get_block_size</b>(3).</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions).</p>
<p>Note that if this command fails, and <b>nbd_get_pread_initialize</b>(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If <b>nbd_get_pread_initialize</b>(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;buf&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_pread can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_PREAD 1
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
<p><b>nbd_aio_pread</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_pread_initialize</b>(3), <b>nbd_pread_structured</b>(3), <b>nbd_set_pread_initialize</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
