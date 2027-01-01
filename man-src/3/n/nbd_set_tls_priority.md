---
title: "nbd_set_tls_priority(3)"
name: "nbd_set_tls_priority"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_tls_priority/"
description: "nbd_set_tls_priority – set the TLS priority string"
---

<p>nbd_set_tls_priority – set the TLS priority string</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_tls_priority (
       struct nbd_handle *h, const char *priority
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set the TLS priority string. This controls which ciphers, key exchange methods and MACs are used and in what order. See &quot;Priority strings&quot; in the GnuTLS manual</p>
<p>The default is picked at compile time, either using &quot;./configure --with-tls-priority=PRIORITY&quot; or if that was not set then &quot;NORMAL&quot;.</p>
<p>It is not recommended to change this unless you know what you are doing. It may be dangerous to set this from an untrusted source, since it may allow you to read some local configuration files, and possibly downgrade TLS security.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless <b>nbd_set_tls</b>(3) is also used to request or require TLS.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;priority&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_tls_priority can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.24.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_TLS_PRIORITY 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_tls_priority</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_set_uri_allow_tls_priority</b>(3), <b>libnbd</b>(3), https://gnutls.org/manual/html_node/Priority-Strings.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
