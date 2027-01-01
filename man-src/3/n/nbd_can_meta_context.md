---
title: "nbd_can_meta_context(3)"
name: "nbd_can_meta_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_can_meta_context/"
description: "nbd_can_meta_context – does the server support a specific meta context?"
---

<p>nbd_can_meta_context – does the server support a specific meta context?</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_can_meta_context (
       struct nbd_handle *h, const char *metacontext
     );</code></pre><h2>DESCRIPTION</h2>
<p>Returns true if the server supports the given meta context (see <b>nbd_add_meta_context</b>(3)). Returns false if the server does not. It is possible for this command to fail if meta contexts were requested but there is a missing or failed attempt at NBD_OPT_SET_META_CONTEXT during option negotiation.</p>
<p>If the server supports block status filtering (see <b>nbd_can_block_status_payload</b>(3), this function must return true for any filter name passed to <b>nbd_block_status_filter</b>(3).</p>
<p>The single parameter is the name of the metadata context, for example &quot;LIBNBD_CONTEXT_BASE_ALLOCATION&quot;. <b>&lt;libnbd.h&gt;</b> includes defined constants for well-known namespace contexts beginning with &quot;LIBNBD_CONTEXT_&quot;, but you are free to pass in other contexts.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;metacontext&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_can_meta_context can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CAN_META_CONTEXT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_aio_block_status_64</b>(3), <b>nbd_block_status_64</b>(3), <b>nbd_block_status_filter</b>(3), <b>nbd_can_block_status_payload</b>(3), <b>nbd_create</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_set_request_meta_context</b>(3), &quot;Flag calls&quot; in <b>libnbd</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
