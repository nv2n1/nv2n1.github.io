---
title: "nbd_set_strict_mode(3)"
name: "nbd_set_strict_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_strict_mode/"
description: "nbd_set_strict_mode – control how strictly to follow NBD protocol"
---

<p>nbd_set_strict_mode – control how strictly to follow NBD protocol</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_strict_mode (
       struct nbd_handle *h, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>By default, libnbd tries to detect requests that would trigger undefined behavior in the NBD protocol, and rejects them client side without causing any network traffic, rather than risking undefined server behavior. However, for integration testing, it can be handy to relax the strictness of libnbd, to coerce it into sending such requests over the network for testing the robustness of the server in dealing with such traffic.</p>
<p>The &quot;flags&quot; argument is a bitmask, including zero or more of the following strictness flags:</p>
<dl> 
<dt>&quot;LIBNBD_STRICT_COMMANDS&quot; = 0x1</dt> 
<dd>If set, this flag rejects client requests that do not comply with the set of advertised server flags (for example, attempting a write on a read-only server, or attempting to use &quot;LIBNBD_CMD_FLAG_FUA&quot; when <b>nbd_can_fua</b>(3) returned false). If clear, this flag relies on the server to reject unexpected commands.</dd> 
<dt>&quot;LIBNBD_STRICT_FLAGS&quot; = 0x2</dt> 
<dd>If set, this flag rejects client requests that attempt to set a command flag not recognized by libnbd (those outside of &quot;LIBNBD_CMD_FLAG_MASK&quot;), or a flag not normally associated with a command (such as using &quot;LIBNBD_CMD_FLAG_FUA&quot; on a read command). If clear, all flags are sent on to the server, even if sending such a flag may cause the server to change its reply in a manner that confuses libnbd, perhaps causing deadlock or ending the connection. <p>Flags that are known by libnbd as associated with a given command (such as &quot;LIBNBD_CMD_FLAG_DF&quot; for <b>nbd_pread_structured</b>(3) gated by <b>nbd_can_df</b>(3)) are controlled by &quot;LIBNBD_STRICT_COMMANDS&quot; instead; and &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; is managed automatically by libnbd unless &quot;LIBNBD_STRICT_AUTO_FLAG&quot; is disabled.</p> <p>Note that the NBD protocol only supports 16 bits of command flags, even though the libnbd API uses &quot;uint32_t&quot;; bits outside of the range permitted by the protocol are always a client-side error.</p> </dd> 
<dt>&quot;LIBNBD_STRICT_BOUNDS&quot; = 0x4</dt> 
<dd>If set, this flag rejects client requests that would exceed the export bounds without sending any traffic to the server. If clear, this flag relies on the server to detect out-of-bounds requests.</dd> 
<dt>&quot;LIBNBD_STRICT_ZERO_SIZE&quot; = 0x8</dt> 
<dd>If set, this flag rejects client requests with length 0. If clear, this permits zero-length requests to the server, which may produce undefined results.</dd> 
<dt>&quot;LIBNBD_STRICT_ALIGN&quot; = 0x10</dt> 
<dd>If set, and the server provided minimum block sizes (see &quot;LIBNBD_SIZE_MINIMUM&quot; for <b>nbd_get_block_size</b>(3)), this flag rejects client requests that do not have length and offset aligned to the server's minimum requirements, except for an unaligned length that extends to the end of an image with an overall unaligned size. If clear, all unaligned requests are sent to the server, where it is up to the server whether to honor or reject the request.</dd> 
<dt>&quot;LIBNBD_STRICT_PAYLOAD&quot; = 0x20</dt> 
<dd>If set, the client refuses to send a command to the server with more than libnbd's outgoing payload maximum (see &quot;LIBNBD_SIZE_PAYLOAD&quot; for <b>nbd_get_block_size</b>(3)), whether or not the server advertised a block size maximum. If clear, oversize requests up to 64MiB may be attempted, although requests larger than 32MiB are liable to cause some servers to disconnect.</dd> 
<dt>&quot;LIBNBD_STRICT_AUTO_FLAG&quot; = 0x40</dt> 
<dd>If set, commands that accept the &quot;LIBNBD_CMD_FLAG_PAYLOAD_LEN&quot; flag (such as <b>nbd_pwrite</b>(3) and nbd_block_status_filter(3)) ignore the presence or absence of that flag from the caller, instead sending the value over the wire that matches the server's expectations based on whether extended headers were negotiated when the connection was made. If clear, the caller takes on the responsibility for whether the payload length flag is set or clear during the affected command, which can be useful during integration testing but is more likely to lead to undefined behavior.</dd>
</dl>
<p>For convenience, the constant &quot;LIBNBD_STRICT_MASK&quot; is available to describe all strictness flags supported by this build of libnbd. Future versions of libnbd may add further flags, which are likely to be enabled by default for additional client-side filtering. As such, when attempting to relax only one specific bit while keeping remaining checks at the client side, it is wiser to first call <b>nbd_get_strict_mode</b>(3) and modify that value, rather than blindly setting a constant value.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.6.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_STRICT_MODE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_can_df</b>(3), <b>nbd_can_fua</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_strict_mode</b>(3), <b>nbd_pread_structured</b>(3), <b>nbd_pwrite</b>(3), <b>nbd_set_handshake_flags</b>(3), <b>nbd_stats_bytes_received</b>(3), <b>nbd_stats_bytes_sent</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
