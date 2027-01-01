---
title: "nbd_set_export_name(3)"
name: "nbd_set_export_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_export_name/"
description: "nbd_set_export_name – set the export name"
---

<p>nbd_set_export_name – set the export name</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_export_name (
       struct nbd_handle *h, const char *export_name
     );</code></pre><h2>DESCRIPTION</h2>
<p>Some NBD servers can serve multiple disk images (&quot;exports&quot;). The export is picked by the client, by requesting an export name during the negotiation phase. The default export is the empty string &quot;&quot;.</p>
<p>Some NBD servers ignore this and serve the same content regardless. This is only relevant when connecting to servers using the newstyle protocol as the oldstyle protocol did not support export names.</p>
<p>The NBD protocol limits export names to 4096 bytes, but servers may not support the full length. The encoding of export names is always UTF-8.</p>
<p>When option mode is not in use, the export name must be set before beginning a connection. However, when <b>nbd_set_opt_mode</b>(3) has enabled option mode, it is possible to change the export name prior to <b>nbd_opt_go</b>(3). In particular, the use of <b>nbd_opt_list</b>(3) during negotiation can be used to determine a name the server is likely to accept, and <b>nbd_opt_info</b>(3) can be used to learn details about an export before connecting.</p>
<p>This call may be skipped if using <b>nbd_connect_uri</b>(3) to connect to a URI that includes an export name.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;export_name&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_set_export_name can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ✅ allowed              │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_EXPORT_NAME 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_canonical_export_name</b>(3), <b>nbd_get_export_name</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_list</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
