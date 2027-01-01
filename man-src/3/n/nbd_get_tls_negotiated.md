---
title: "nbd_get_tls_negotiated(3)"
name: "nbd_get_tls_negotiated"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_tls_negotiated/"
description: "nbd_get_tls_negotiated – find out if TLS was negotiated on a connection"
---

<p>nbd_get_tls_negotiated – find out if TLS was negotiated on a connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_get_tls_negotiated (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>After connecting you may call this to find out if the connection is using TLS.</p>
<p>This is normally useful only if you set the TLS request mode to &quot;LIBNBD_TLS_ALLOW&quot; (see <b>nbd_set_tls</b>(3)), because in this mode we try to use TLS but fall back to unencrypted if it was not available. This function will tell you if TLS was negotiated or not.</p>
<p>In &quot;LIBNBD_TLS_REQUIRE&quot; mode (the most secure) the connection would have failed if TLS could not be negotiated. With &quot;LIBNBD_TLS_DISABLE&quot; mode, TLS is not tried automatically; but if the NBD server uses the less-common &quot;SELECTIVETLS&quot; mode, this function reports whether a manual <b>nbd_opt_starttls</b>(3) enabled TLS or if the connection is still plaintext.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_tls_negotiated can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.2.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_TLS_NEGOTIATED 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_tls</b>(3), <b>nbd_opt_starttls</b>(3), <b>nbd_set_tls</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
