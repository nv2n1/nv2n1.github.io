---
title: "nbd_get_extended_headers_negotiated(3)"
name: "nbd_get_extended_headers_negotiated"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_extended_headers_negotiated/"
description: "nbd_get_extended_headers_negotiated – see if extended headers are in use"
---

<p>nbd_get_extended_headers_negotiated – see if extended headers are in use</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_get_extended_headers_negotiated (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>After connecting you may call this to find out if the connection is using extended headers. Note that this setting is sticky; this can return true even after a second <b>nbd_opt_extended_headers</b>(3) returns false because the server detected a duplicate request.</p>
<p>When extended headers are not in use, commands are limited to a 32-bit length, even when the libnbd API uses a 64-bit parameter to express the length. But even when extended headers are supported, the server may enforce other limits, visible through <b>nbd_get_block_size</b>(3).</p>
<p>Note that when extended headers are negotiated, you should prefer the use of <b>nbd_block_status_64</b>(3) instead of <b>nbd_block_status</b>(3) if any of the meta contexts you requested via <b>nbd_add_meta_context</b>(3) might return 64-bit status values; however, all of the well-known meta contexts covered by current &quot;LIBNBD_CONTEXT_*&quot; constants only return 32-bit status.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_extended_headers_negotiated can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.18.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_EXTENDED_HEADERS_NEGOTIATED 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_block_status</b>(3), <b>nbd_block_status_64</b>(3), <b>nbd_cache</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_protocol</b>(3), <b>nbd_get_request_extended_headers</b>(3), <b>nbd_get_structured_replies_negotiated</b>(3), <b>nbd_opt_extended_headers</b>(3), <b>nbd_set_request_extended_headers</b>(3), <b>nbd_trim</b>(3), <b>nbd_zero</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
