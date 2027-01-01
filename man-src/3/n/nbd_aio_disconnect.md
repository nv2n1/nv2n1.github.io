---
title: "nbd_aio_disconnect(3)"
name: "nbd_aio_disconnect"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_disconnect/"
description: "nbd_aio_disconnect – disconnect from the NBD server"
---

<p>nbd_aio_disconnect – disconnect from the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_aio_disconnect (
       struct nbd_handle *h, uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue the disconnect command to the NBD server. This is not a normal command because NBD servers are not obliged to send a reply. Instead you should wait for <b>nbd_aio_is_closed</b>(3) to become true on the connection. Once this command is issued, you cannot issue any further commands.</p>
<p>Although libnbd does not prevent you from issuing this command while still waiting on the replies to previous commands, the NBD protocol recommends that you wait until there are no other commands in flight (see <b>nbd_aio_in_flight</b>(3)), to give the server a better chance at a clean shutdown.</p>
<p>The &quot;flags&quot; parameter must be 0 for now (it exists for future NBD protocol extensions). There is no direct synchronous counterpart; however, <b>nbd_shutdown</b>(3) will call this function if appropriate.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_disconnect can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_DISCONNECT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_in_flight</b>(3), <b>nbd_aio_is_closed</b>(3), <b>nbd_create</b>(3), <b>nbd_shutdown</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
