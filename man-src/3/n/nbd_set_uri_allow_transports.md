---
title: "nbd_set_uri_allow_transports(3)"
name: "nbd_set_uri_allow_transports"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_uri_allow_transports/"
description: "nbd_set_uri_allow_transports – set the allowed transports in NBD URIs"
---

<p>nbd_set_uri_allow_transports – set the allowed transports in NBD URIs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_uri_allow_transports (
       struct nbd_handle *h, uint32_t mask
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set which transports are allowed to appear in NBD URIs. The default is to allow any transport.</p>
<p>The &quot;mask&quot; parameter may contain any of the following flags ORed together:</p>
<dl> 
<dt>&quot;LIBNBD_ALLOW_TRANSPORT_TCP&quot; = 0x1</dt> 
 
<dt>&quot;LIBNBD_ALLOW_TRANSPORT_UNIX&quot; = 0x2</dt> 
 
<dt>&quot;LIBNBD_ALLOW_TRANSPORT_VSOCK&quot; = 0x4</dt> 
 
<dt>&quot;LIBNBD_ALLOW_TRANSPORT_SSH&quot; = 0x8</dt> 

</dl>
<p>For convenience, the constant &quot;LIBNBD_ALLOW_TRANSPORT_MASK&quot; is available to describe all transports recognized by this build of libnbd. A future version of the library may add new flags.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_uri_allow_transports can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_SET_URI_ALLOW_TRANSPORTS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_set_uri_allow_tls</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
