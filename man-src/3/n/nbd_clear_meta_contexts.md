---
title: "nbd_clear_meta_contexts(3)"
name: "nbd_clear_meta_contexts"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_clear_meta_contexts/"
description: "nbd_clear_meta_contexts – reset the list of requested meta contexts"
---

<p>nbd_clear_meta_contexts – reset the list of requested meta contexts</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_clear_meta_contexts (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>During connection libnbd can negotiate zero or more metadata contexts with the server. Metadata contexts are features (such as &quot;base:allocation&quot;) which describe information returned by the <b>nbd_block_status_64</b>(3) command (for &quot;base:allocation&quot; this is whether blocks of data are allocated, zero or sparse).</p>
<p>This command resets the list of meta contexts to request back to an empty list, for re-population by further use of <b>nbd_add_meta_context</b>(3). It is primarily useful when option negotiation mode is selected (see <b>nbd_set_opt_mode</b>(3)), for altering the list of attempted contexts between subsequent export queries.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_clear_meta_contexts can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.6.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CLEAR_META_CONTEXTS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_block_status_64</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_create</b>(3), <b>nbd_get_meta_context</b>(3), <b>nbd_get_nr_meta_contexts</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
