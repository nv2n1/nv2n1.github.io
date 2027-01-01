---
title: "nbd_set_handshake_flags(3)"
name: "nbd_set_handshake_flags"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_handshake_flags/"
description: "nbd_set_handshake_flags – control use of handshake flags"
---

<p>nbd_set_handshake_flags – control use of handshake flags</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_handshake_flags (
       struct nbd_handle *h, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>By default, libnbd tries to negotiate all possible handshake flags that are also supported by the server, since omitting a handshake flag can prevent the use of other functionality such as TLS encryption or structured replies. However, for integration testing, it can be useful to reduce the set of flags supported by the client to test that a particular server can handle various clients that were compliant to older versions of the NBD specification.</p>
<p>The &quot;flags&quot; argument is a bitmask, including zero or more of the following handshake flags:</p>
<dl> 
<dt>&quot;LIBNBD_HANDSHAKE_FLAG_FIXED_NEWSTYLE&quot; = 1</dt> 
<dd>The server gracefully handles unknown option requests from the client, rather than disconnecting. Without this flag, a client cannot safely request to use extensions such as TLS encryption or structured replies, as the request may cause an older server to drop the connection.</dd> 
<dt>&quot;LIBNBD_HANDSHAKE_FLAG_NO_ZEROES&quot; = 2</dt> 
<dd>If the client is forced to use &quot;NBD_OPT_EXPORT_NAME&quot; instead of the preferred &quot;NBD_OPT_GO&quot;, this flag allows the server to send fewer all-zero padding bytes over the connection.</dd>
</dl>
<p>For convenience, the constant &quot;LIBNBD_HANDSHAKE_FLAG_MASK&quot; is available to describe all flags supported by this build of libnbd. Future NBD extensions may add further flags, which in turn may be enabled by default in newer libnbd. As such, when attempting to disable only one specific bit, it is wiser to first call <b>nbd_get_handshake_flags</b>(3) and modify that value, rather than blindly setting a constant value.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_handshake_flags can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_SET_HANDSHAKE_FLAGS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_handshake_flags</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
