---
title: "nbd_add_meta_context(3)"
name: "nbd_add_meta_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_add_meta_context/"
description: "nbd_add_meta_context – ask server to negotiate metadata context"
---

<p>nbd_add_meta_context – ask server to negotiate metadata context</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_add_meta_context (
       struct nbd_handle *h, const char *name
     );</code></pre><h2>DESCRIPTION</h2>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the <b>nbd_block_status_64</b>(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This call adds one metadata context to the list to be negotiated. You can call it as many times as needed. The list is initially empty when the handle is created; you can check the contents of the list with <b>nbd_get_nr_meta_contexts</b>(3) and <b>nbd_get_meta_context</b>(3), or clear it with <b>nbd_clear_meta_contexts</b>(3).</p>
<p>The NBD protocol limits meta context names to 4096 bytes, but servers may not support the full length. The encoding of meta context names is always UTF-8.</p>
<p>Not all servers support all metadata contexts. To learn if a context was actually negotiated, call <b>nbd_can_meta_context</b>(3) after connecting.</p>
<p>The single parameter is the name of the metadata context, for example &quot;LIBNBD_CONTEXT_BASE_ALLOCATION&quot;. <b>&lt;libnbd.h&gt;</b> includes defined constants beginning with &quot;LIBNBD_CONTEXT_&quot; for some well-known contexts, but you are free to pass in other contexts.</p>
<p>Other metadata contexts are server-specific, but include &quot;qemu:dirty-bitmap:...&quot; and &quot;qemu:allocation-depth&quot; for qemu-nbd (see qemu-nbd <i>-B</i> and <i>-A</i> options).</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;name&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_add_meta_context can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_ADD_META_CONTEXT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_block_status_64</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_clear_meta_contexts</b>(3), <b>nbd_create</b>(3), <b>nbd_get_meta_context</b>(3), <b>nbd_get_nr_meta_contexts</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
