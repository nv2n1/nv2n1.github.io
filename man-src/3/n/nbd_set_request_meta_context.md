---
title: "nbd_set_request_meta_context(3)"
name: "nbd_set_request_meta_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_request_meta_context/"
description: "nbd_set_request_meta_context – control whether connect automatically requests meta contexts"
---

<p>nbd_set_request_meta_context – control whether connect automatically requests meta contexts</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_request_meta_context (
       struct nbd_handle *h, bool request
     );</code></pre><h2>DESCRIPTION</h2>
<p>This function controls whether the act of connecting to an export (all &quot;nbd_connect_*&quot; calls when <b>nbd_set_opt_mode</b>(3) is false, or <b>nbd_opt_go</b>(3) and <b>nbd_opt_info</b>(3) when option mode is enabled) will also try to issue NBD_OPT_SET_META_CONTEXT when the server supports structured replies or extended headers and any contexts were registered by <b>nbd_add_meta_context</b>(3). The default setting is true; however the extra step of negotiating meta contexts is not always desirable: performing both info and go on the same export works without needing to re-negotiate contexts on the second call; integration testing of other servers may benefit from manual invocation of <b>nbd_opt_set_meta_context</b>(3) at other times in the negotiation sequence; and even when using just <b>nbd_opt_info</b>(3), it can be faster to collect the server's results by relying on the callback function passed to <b>nbd_opt_list_meta_context</b>(3) than a series of post-process calls to <b>nbd_can_meta_context</b>(3).</p>
<p>Note that this control has no effect if the server does not negotiate structured replies or extended headers, or if the client did not request any contexts via <b>nbd_add_meta_context</b>(3). Setting this control to false may cause <b>nbd_block_status</b>(3) to fail.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_request_meta_context can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.16.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_REQUEST_META_CONTEXT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_block_status</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_create</b>(3), <b>nbd_get_request_meta_context</b>(3), <b>nbd_get_structured_replies_negotiated</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_list_meta_context</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
