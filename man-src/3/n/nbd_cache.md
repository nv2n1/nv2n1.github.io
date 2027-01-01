---
title: "nbd_cache(3)"
name: "nbd_cache"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_cache/"
description: "nbd_cache – send cache (prefetch) command to the NBD server"
---

<p>nbd_cache – send cache (prefetch) command to the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_cache (
       struct nbd_handle *h, uint64_t count,
       uint64_t offset, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue the cache (prefetch) command to the NBD server, which if supported by the server causes data to be prefetched into faster storage by the server, speeding up a subsequent <b>nbd_pread</b>(3) call. The server can also silently ignore this command. Note this will generally return an error if <b>nbd_can_cache</b>(3) is false.</p>
<p>Note that not all servers can support a &quot;count&quot; of 4GiB or larger; <b>nbd_get_extended_headers_negotiated</b>(3) indicates which servers will parse a request larger than 32 bits. The NBD protocol does not yet have a way for a client to learn if the server will enforce an even smaller maximum cache size, although a future extension may add a constraint visible in <b>nbd_get_block_size</b>(3).</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_cache can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_CACHE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_cache</b>(3), <b>nbd_can_cache</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_pread</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
