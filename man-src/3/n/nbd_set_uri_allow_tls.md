---
title: "nbd_set_uri_allow_tls(3)"
name: "nbd_set_uri_allow_tls"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_uri_allow_tls/"
description: "nbd_set_uri_allow_tls – set the allowed TLS settings in NBD URIs"
---

<p>nbd_set_uri_allow_tls – set the allowed TLS settings in NBD URIs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_uri_allow_tls (
       struct nbd_handle *h, int tls
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set which TLS settings are allowed to appear in NBD URIs. The default is to allow either non-TLS or TLS URIs.</p>
<p>The &quot;tls&quot; parameter can be:</p>
<dl> 
<dt>&quot;LIBNBD_TLS_DISABLE&quot;</dt> 
<dd>TLS URIs are not permitted, ie. a URI such as &quot;nbds://...&quot; will be rejected.</dd> 
<dt>&quot;LIBNBD_TLS_ALLOW&quot;</dt> 
<dd>This is the default. TLS may be used or not, depending on whether the URI uses &quot;nbds&quot; or &quot;nbd&quot;.</dd> 
<dt>&quot;LIBNBD_TLS_REQUIRE&quot;</dt> 
<dd>TLS URIs are required. All URIs must use &quot;nbds&quot;.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_uri_allow_tls can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.2.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_URI_ALLOW_TLS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_set_uri_allow_transports</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
