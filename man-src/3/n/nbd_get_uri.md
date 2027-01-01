---
title: "nbd_get_uri(3)"
name: "nbd_get_uri"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_uri/"
description: "nbd_get_uri – construct an NBD URI for a connection"
---

<p>nbd_get_uri – construct an NBD URI for a connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 char * nbd_get_uri (
          struct nbd_handle *h
        );</code></pre><h2>DESCRIPTION</h2>
<p>This makes a best effort attempt to construct an NBD URI which could be used to connect back to the same server (using <b>nbd_connect_uri</b>(3)).</p>
<p>In some cases there is not enough information in the handle to successfully create a URI (eg. if you connected with <b>nbd_connect_socket</b>(3)). In such cases the call returns &quot;NULL&quot; and further diagnostic information is available via <b>nbd_get_errno</b>(3) and <b>nbd_get_error</b>(3) as usual.</p>
<p>Even if a URI is returned it is not guaranteed to work, and it may not be optimal.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) <i>--uri</i> option is a way to access this API from shell scripts.</p> <h2>RETURN VALUE</h2>
<p>This call returns a string. The caller must free the returned string to avoid a memory leak.</p> <h2>ERRORS</h2>
<p>On error &quot;NULL&quot; is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_uri can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ✅ allowed              │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ✅ allowed              │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.8.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_URI 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_uri</b>(3), <b>nbd_connect_socket</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_errno</b>(3), <b>nbd_get_error</b>(3), <b>nbd_is_uri</b>(3), <b>nbd_supports_uri</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
