---
title: "nbd_get_canonical_export_name(3)"
name: "nbd_get_canonical_export_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_canonical_export_name/"
description: "nbd_get_canonical_export_name – return the canonical export name, if the server has one"
---

<p>nbd_get_canonical_export_name – return the canonical export name, if the server has one</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 char * nbd_get_canonical_export_name (
          struct nbd_handle *h
        );</code></pre><h2>DESCRIPTION</h2>
<p>The NBD protocol permits a server to report an optional canonical export name, which may differ from the client's request (as set by <b>nbd_set_export_name</b>(3) or <b>nbd_connect_uri</b>(3)). This function accesses any name returned by the server; it may be the same as the client request, but is more likely to differ when the client requested a connection to the default export name (an empty string &quot;&quot;).</p>
<p>Some servers are unlikely to report a canonical name unless the client specifically hinted about wanting it, via <b>nbd_set_full_info</b>(3).</p> <h2>RETURN VALUE</h2>
<p>This call returns a string. The caller must free the returned string to avoid a memory leak.</p> <h2>ERRORS</h2>
<p>On error &quot;NULL&quot; is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_canonical_export_name can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_CANONICAL_EXPORT_NAME 1
</pre> <h2>EXAMPLE</h2>
<p>This example is also available as <i>examples/server-flags.c</i> in the libnbd source code.</p>

<pre> /* This example shows how to connect to an NBD
  * server and print the export flags.
  *
  * You can test it with nbdkit like this:
  *
  * nbdkit -U - memory 1M \
  *   --run './server-flags $unixsocket'
  */
 #include &lt;stdio.h&gt;
 #include &lt;stdlib.h&gt;
 #include &lt;stdbool.h&gt;
 #include &lt;libnbd.h&gt;
 int
 main (int argc, char *argv[])
 {
   struct nbd_handle *nbd;
   char *str;
   int flag;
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
   /* Request full information. */
 #if LIBNBD_HAVE_NBD_SET_FULL_INFO /* Added in 1.4 */
   if (nbd_set_full_info (nbd, true) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
 #endif
   /* Connect to the NBD server over a
    * Unix domain socket.
    */
   if (nbd_connect_unix (nbd, argv[1]) == -1) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     exit (EXIT_FAILURE);
   }
   /* See if the server provided extra details,
    * using functions added in 1.4
    */
 #if LIBNBD_HAVE_NBD_GET_EXPORT_DESCRIPTION
   str = nbd_get_canonical_export_name (nbd);
   if (str)
     printf (&quot;canonical_name = %s\n&quot;, str);
   free (str);
   str = nbd_get_export_description (nbd);
   if (str)
     printf (&quot;description = %s\n&quot;, str);
   free (str);
 #endif
   /* Read and print the flags. */
 #define PRINT_FLAG(flag_fn)                     \
   flag = flag_fn (nbd);                         \
   if (flag == -1) {                             \
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ()); \
     exit (EXIT_FAILURE);                        \
   }                                             \
   printf (#flag_fn &quot; = %s\n&quot;,                   \
           flag ? &quot;true&quot; : &quot;false&quot;);
   PRINT_FLAG (nbd_can_cache);
   PRINT_FLAG (nbd_can_df);
   PRINT_FLAG (nbd_can_flush);
   PRINT_FLAG (nbd_can_fua);
   PRINT_FLAG (nbd_can_multi_conn);
   PRINT_FLAG (nbd_can_trim);
   PRINT_FLAG (nbd_can_zero);
 #if LIBNBD_HAVE_NBD_CAN_FAST_ZERO
   /* Added in 1.2 */
   PRINT_FLAG (nbd_can_fast_zero);
 #endif
 #if LIBNBD_HAVE_NBD_CAN_BLOCK_STATUS_PAYLOAD
   /* Added in 1.18 */
   PRINT_FLAG (nbd_can_block_status_payload);
 #endif
   PRINT_FLAG (nbd_is_read_only);
   PRINT_FLAG (nbd_is_rotational);
   /* Close the libnbd handle. */
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_export_name</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_full_info</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
