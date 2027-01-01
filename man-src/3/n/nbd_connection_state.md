---
title: "nbd_connection_state(3)"
name: "nbd_connection_state"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_connection_state/"
description: "nbd_connection_state – return string describing the state of the connection"
---

<p>nbd_connection_state – return string describing the state of the connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 const char * nbd_connection_state (
                struct nbd_handle *h
              );</code></pre><h2>DESCRIPTION</h2>
<p>Returns a descriptive string for the state of the connection. This can be used for debugging or troubleshooting, but you should not rely on the state of connections since it may change in future versions.</p> <h2>RETURN VALUE</h2>
<p>This call returns a statically allocated string, valid for the lifetime of the process or until libnbd is unloaded by <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). You <b>must not</b> try to free the string.</p> <h2>ERRORS</h2>
<p>On error &quot;NULL&quot; is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_CONNECTION_STATE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
