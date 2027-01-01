---
title: "nbd_opt_info(3)"
name: "nbd_opt_info"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_info/"
description: "nbd_opt_info – request the server for information about an export"
---

<p>nbd_opt_info – request the server for information about an export</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_opt_info (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server supply information about the export name previously specified by the most recent <b>nbd_set_export_name</b>(3) or <b>nbd_connect_uri</b>(3). This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode.</p>
<p>If successful, functions like <b>nbd_is_read_only</b>(3) and <b>nbd_get_size</b>(3) will report details about that export. If <b>nbd_set_request_meta_context</b>(3) is set (the default) and structured replies or extended headers were negotiated, it is also valid to use <b>nbd_can_meta_context</b>(3) after this call. However, it may be more efficient to clear that setting and manually utilize <b>nbd_opt_list_meta_context</b>(3) with its callback approach, for learning which contexts an export supports. In general, if <b>nbd_opt_go</b>(3) is called next, that call will likely succeed with the details remaining the same, although this is not guaranteed by all servers.</p>
<p>Not all servers understand this request, and even when it is understood, the server might fail the request even when a corresponding <b>nbd_opt_go</b>(3) would succeed.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_info can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_INFO 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_opt_info</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_size</b>(3), <b>nbd_is_read_only</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_list_meta_context</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_request_meta_context</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
