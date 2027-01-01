---
title: "nbd_connect_vsock(3)"
name: "nbd_connect_vsock"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connect_vsock/"
description: "nbd_connect_vsock – connect to NBD server over AF_VSOCK protocol"
---

<p>nbd_connect_vsock – connect to NBD server over AF_VSOCK protocol</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_connect_vsock (
       struct nbd_handle *h, uint32_t cid, uint32_t port
     );</code></pre><h2>DESCRIPTION</h2>
<p>Connect (synchronously) over the &quot;AF_VSOCK&quot; protocol from a virtual machine to an NBD server, usually running on the host. The &quot;cid&quot; and &quot;port&quot; parameters specify the server address. Usually &quot;cid&quot; should be 2 (to connect to the host), and &quot;port&quot; might be 10809 or another port number assigned to you by the host administrator.</p>
<p>Not all systems support &quot;AF_VSOCK&quot;; to determine if libnbd was built on a system with vsock support, see <b>nbd_supports_vsock</b>(3).</p>
<p>This call returns when the connection has been made. By default, this proceeds all the way to transmission phase, but <b>nbd_set_opt_mode</b>(3) can be used for manual control over option negotiation performed before transmission phase.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_connect_vsock can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_CONNECT_VSOCK 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_vsock</b>(3), <b>nbd_create</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_supports_vsock</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
