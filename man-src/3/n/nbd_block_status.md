---
title: "nbd_block_status(3)"
name: "nbd_block_status"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_block_status/"
description: "nbd_block_status – send block status command, with 32-bit callback"
---

<p>nbd_block_status – send block status command, with 32-bit callback</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data,
                    const char *metacontext,
                    uint64_t offset, uint32_t *entries,
                    size_t nr_entries, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_extent_callback;
 int nbd_block_status (
       struct nbd_handle *h, uint64_t count,
       uint64_t offset, nbd_extent_callback extent_callback,
       uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue the block status command to the NBD server. If supported by the server, this causes metadata context information about blocks beginning from the specified offset to be returned. The &quot;count&quot; parameter is a hint: the server may choose to return less status, or the final block may extend beyond the requested range. If multiple contexts are supported, the number of blocks and cumulative length of those blocks need not be identical between contexts.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; <b>nbd_get_extended_headers_negotiated</b>(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum block status size, although a future extension may add a constraint visible in <b>nbd_get_block_size</b>(3). Furthermore, this function is inherently limited to 32-bit values. If the server replies with a larger extent, the length of that extent will be truncated to just below 32 bits and any further extents from the server will be ignored. If the server replies with a status value larger than 32 bits (only possible when extended headers are in use), the callback function will be passed an &quot;EOVERFLOW&quot; error. To get the full extent information from a server that supports 64-bit extents, you must use <b>nbd_block_status_64</b>(3).</p>
<p>Depending on which metadata contexts were enabled before connecting (see <b>nbd_add_meta_context</b>(3)) and which are supported by the server (see <b>nbd_can_meta_context</b>(3)) this call returns information about extents by calling back to the &quot;extent&quot; function. The callback cannot call &quot;nbd_*&quot; APIs on the same handle since it holds the handle lock and will cause a deadlock. If the callback returns -1, and no earlier error has been detected, then the overall block status command will fail with any non-zero value stored into the callback's &quot;error&quot; parameter (with a default of &quot;EPROTO&quot;); but any further contexts will still invoke the callback.</p>
<p>The &quot;extent&quot; function is called once per type of metadata available, with the &quot;user_data&quot; passed to this function. The &quot;metacontext&quot; parameter is a string such as &quot;base:allocation&quot;. The &quot;entries&quot; array is an array of pairs of integers with the first entry in each pair being the length (in bytes) of the block and the second entry being a status/flags field which is specific to the metadata context. The number of pairs passed to the function is &quot;nr_entries/2&quot;. The NBD protocol document in the section about &quot;NBD_REPLY_TYPE_BLOCK_STATUS&quot; describes the meaning of this array; for contexts known to libnbd, <b>&lt;libnbd.h&gt;</b> contains constants beginning with &quot;LIBNBD_STATE_&quot; that may help decipher the values. On entry to the callback, the &quot;error&quot; parameter contains the errno value of any previously detected error, but even if an earlier error was detected, the current &quot;metacontext&quot; and &quot;entries&quot; are valid.</p>
<p>It is possible for the extent function to be called more times than you expect (if the server is buggy), so always check the &quot;metacontext&quot; field to ensure you are receiving the data you expect. It is also possible that the extent function is not called at all, even for metadata contexts that you requested. This indicates either that the server doesn't support the context or for some other reason cannot return the data.</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_REQ_ONE&quot; meaning that the server should return only one extent per metadata context where that extent does not exceed &quot;count&quot; bytes; however, libnbd does not validate that the server obeyed the flag.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_block_status can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_BLOCK_STATUS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_aio_block_status</b>(3), <b>nbd_block_status_64</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
