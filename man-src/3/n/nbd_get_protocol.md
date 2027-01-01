---
title: "nbd_get_protocol(3)"
name: "nbd_get_protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_protocol/"
description: "nbd_get_protocol – return the NBD protocol variant"
---

<p>nbd_get_protocol – return the NBD protocol variant</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 const char * nbd_get_protocol (
                struct nbd_handle *h
              );</code></pre><h2>DESCRIPTION</h2>
<p>Return the NBD protocol variant in use on the connection. At the moment this returns one of the strings &quot;oldstyle&quot;, &quot;newstyle&quot; or &quot;newstyle-fixed&quot;. Other strings might be returned in the future. Most modern NBD servers use &quot;newstyle-fixed&quot;.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p> <h2>RETURN VALUE</h2>
<p>This call returns a statically allocated string, valid for the lifetime of the process or until libnbd is unloaded by <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). You <b>must not</b> try to free the string.</p> <h2>ERRORS</h2>
<p>On error &quot;NULL&quot; is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_protocol can be called when the handle is in the following states:</p>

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

<pre> #define LIBNBD_HAVE_NBD_GET_PROTOCOL 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_handshake_flags</b>(3), <b>nbd_get_structured_replies_negotiated</b>(3), <b>nbd_get_tls_negotiated</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
