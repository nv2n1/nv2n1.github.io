---
title: "nbd_is_uri(3)"
name: "nbd_is_uri"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_is_uri/"
description: "nbd_is_uri – detect if a string could be an NBD URI"
---

<p>nbd_is_uri – detect if a string could be an NBD URI</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_is_uri (
       struct nbd_handle *h, const char *uri
     );</code></pre><h2>DESCRIPTION</h2>
<p>Detect if the parameter &quot;uri&quot; could be an NBD URI or not. The function returns true if &quot;uri&quot; is likely to be an NBD URI, or false if not.</p>
<p>This can be used to write programs that take either a URI or something else like a filename as a parameter. <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) is one such program.</p>
<p>The current test is heuristic. In particular it <i>does not</i> guarantee that <b>nbd_connect_uri</b>(3) will work.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;uri&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.22.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_IS_URI 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect_uri</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_uri</b>(3), <b>nbd_supports_uri</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
