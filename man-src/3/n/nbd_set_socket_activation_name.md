---
title: "nbd_set_socket_activation_name(3)"
name: "nbd_set_socket_activation_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_socket_activation_name/"
description: "nbd_set_socket_activation_name – set the socket activation name"
---

<p>nbd_set_socket_activation_name – set the socket activation name</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_socket_activation_name (
       struct nbd_handle *h, const char *socket_name
     );</code></pre><h2>DESCRIPTION</h2>
<p>When running an NBD server using <b>nbd_connect_systemd_socket_activation</b>(3) you can optionally name the socket. Call this function before connecting to the server.</p>
<p>Some servers such as <b><a href="/docs/linux/man/1-qemu-storage-daemon/">qemu-storage-daemon</a></b>(1) can use this information to associate the socket with a name used on the command line, but most servers will ignore it. The name is passed through the &quot;LISTEN_FDNAMES&quot; environment variable.</p>
<p>The parameter &quot;socket_name&quot; can be a short alphanumeric string. If it is set to the empty string (also the default when the handle is created) then the name &quot;unknown&quot; will be seen by the server.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;socket_name&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_socket_activation_name can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.16.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_SOCKET_ACTIVATION_NAME 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_systemd_socket_activation</b>(3), <b>nbd_create</b>(3), <b>nbd_get_socket_activation_name</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
