---
title: "nbd_set_tls_hostname(3)"
name: "nbd_set_tls_hostname"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_tls_hostname/"
description: "nbd_set_tls_hostname – set the TLS hostname"
---

<p>nbd_set_tls_hostname – set the TLS hostname</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_tls_hostname (
       struct nbd_handle *h, const char *hostname
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set the TLS server hostname. This is used in preference to the hostname supplied when connecting (eg. through <b>nbd_connect_tcp</b>(3)), or when there is no explicit hostname at all (<b>nbd_connect_unix</b>(3)). It can be useful when you are connecting to a proxy which is forwarding the data to the final server, to specify the name of the final server so that the server's certificate can be checked.</p>
<p>This function may be called regardless of whether TLS is supported, but will have no effect unless <b>nbd_set_tls</b>(3) is also used to request or require TLS.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;hostname&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_tls_hostname can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.22.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_TLS_HOSTNAME 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_tcp</b>(3), <b>nbd_connect_unix</b>(3), <b>nbd_create</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_set_tls_username</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
