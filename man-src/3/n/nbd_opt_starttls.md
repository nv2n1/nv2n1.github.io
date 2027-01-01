---
title: "nbd_opt_starttls(3)"
name: "nbd_opt_starttls"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_starttls/"
description: "nbd_opt_starttls – request the server to initiate TLS"
---

<p>nbd_opt_starttls – request the server to initiate TLS</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_opt_starttls (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server initiate a secure TLS connection, by sending &quot;NBD_OPT_STARTTLS&quot;. This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode; furthermore, if you use <b>nbd_set_tls</b>(3) to request anything other than the default of &quot;LIBNBD_TLS_DISABLE&quot;, then libnbd will have already attempted a TLS connection prior to allowing you control over option negotiation. This command is disabled if <b>nbd_supports_tls</b>(3) reports false.</p>
<p>This function is mainly useful for integration testing of corner cases in server handling; in particular, misuse of this function when coupled with a server that is not careful about resetting stateful commands such as <b>nbd_opt_structured_reply</b>(3) could result in a security hole (see CVE-2021-3716 against nbdkit, for example). Thus, when security is a concern, you should instead prefer to use <b>nbd_set_tls</b>(3) with &quot;LIBNBD_TLS_REQUIRE&quot; and let libnbd negotiate TLS automatically.</p>
<p>This function returns true if the server replies with success, false if the server replies with an error, and fails only if the server does not reply (such as for a loss of connection, which can include when the server rejects credentials supplied during the TLS handshake). Note that the NBD protocol documents that requesting TLS after it is already enabled is a client error; most servers will gracefully fail a second request, but that does not downgrade a TLS session that has already been established, as reported by <b>nbd_get_tls_negotiated</b>(3).</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_starttls can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.16.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_STARTTLS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_opt_starttls</b>(3), <b>nbd_create</b>(3), <b>nbd_get_tls_negotiated</b>(3), <b>nbd_opt_structured_reply</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_supports_tls</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
