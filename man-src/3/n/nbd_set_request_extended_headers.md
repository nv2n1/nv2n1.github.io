---
title: "nbd_set_request_extended_headers(3)"
name: "nbd_set_request_extended_headers"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_request_extended_headers/"
description: "nbd_set_request_extended_headers – control use of extended headers"
---

<p>nbd_set_request_extended_headers – control use of extended headers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_request_extended_headers (
       struct nbd_handle *h, bool request
     );</code></pre><h2>DESCRIPTION</h2>
<p>By default, libnbd tries to negotiate extended headers with the server, as this protocol extension permits the use of 64-bit zero, trim, and block status actions. However, for integration testing, it can be useful to clear this flag rather than find a way to alter the server to fail the negotiation request.</p>
<p>For backwards compatibility, the setting of this knob is ignored if <b>nbd_set_request_structured_replies</b>(3) is also set to false, since the use of extended headers implies structured replies.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_request_extended_headers can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.18.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_REQUEST_EXTENDED_HEADERS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_block_status_64</b>(3), <b>nbd_cache</b>(3), <b>nbd_create</b>(3), <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_get_request_extended_headers</b>(3), <b>nbd_opt_extended_headers</b>(3), <b>nbd_set_handshake_flags</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>nbd_set_strict_mode</b>(3), <b>nbd_trim</b>(3), <b>nbd_zero</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
