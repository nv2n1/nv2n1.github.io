---
title: "nbd_aio_connect_command(3)"
name: "nbd_aio_connect_command"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_connect_command/"
description: "nbd_aio_connect_command – connect to the NBD server"
---

<p>nbd_aio_connect_command – connect to the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_aio_connect_command (
       struct nbd_handle *h, char **argv
     );</code></pre><h2>DESCRIPTION</h2>
<p>Run the command as a subprocess and begin connecting to it over stdin/stdout. Parameters behave as documented in <b>nbd_connect_command</b>(3).</p>
<p>You can check if the connection attempt is still underway by calling <b>nbd_aio_is_connecting</b>(3). If <b>nbd_set_opt_mode</b>(3) is enabled, the connection is ready for manual option negotiation once <b>nbd_aio_is_negotiating</b>(3) returns true; otherwise, the connection attempt will include the NBD handshake, and is ready for use once <b>nbd_aio_is_ready</b>(3) returns true.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;argv&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_connect_command can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_CONNECT_COMMAND 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_is_connecting</b>(3), <b>nbd_aio_is_negotiating</b>(3), <b>nbd_aio_is_ready</b>(3), <b>nbd_connect_command</b>(3), <b>nbd_create</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
