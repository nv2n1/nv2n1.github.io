---
title: "nbd_opt_extended_headers(3)"
name: "nbd_opt_extended_headers"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_extended_headers/"
description: "nbd_opt_extended_headers – request the server to enable extended headers"
---

<p>nbd_opt_extended_headers – request the server to enable extended headers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_opt_extended_headers (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server use extended headers, by sending &quot;NBD_OPT_EXTENDED_HEADERS&quot;. This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode; furthermore, libnbd defaults to automatically requesting this unless you use <b>nbd_set_request_extended_headers</b>(3) or <b>nbd_set_request_structured_replies</b>(3) prior to connecting. This function is mainly useful for integration testing of corner cases in server handling.</p>
<p>This function returns true if the server replies with success, false if the server replies with an error, and fails only if the server does not reply (such as for a loss of connection). Note that some servers fail a second request as redundant; libnbd assumes that once one request has succeeded, then extended headers are supported (as visible by <b>nbd_get_extended_headers_negotiated</b>(3)) regardless if later calls to this function return false. If this function returns true, the use of structured replies is implied.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_extended_headers can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.18.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_EXTENDED_HEADERS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_opt_extended_headers</b>(3), <b>nbd_create</b>(3), <b>nbd_get_extended_headers_negotiated</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_request_extended_headers</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
