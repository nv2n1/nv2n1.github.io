---
title: "nbd_get_export_name(3)"
name: "nbd_get_export_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_export_name/"
description: "nbd_get_export_name – get the export name"
---

<p>nbd_get_export_name – get the export name</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 char * nbd_get_export_name (
          struct nbd_handle *h
        );</code></pre><h2>DESCRIPTION</h2>
<p>Get the export name associated with the handle. This is the name that libnbd requests; see <b>nbd_get_canonical_export_name</b>(3) for determining if the server has a different canonical name for the given export (most common when requesting the default export name of an empty string &quot;&quot;)</p> <h2>RETURN VALUE</h2>
<p>This call returns a string. The caller must free the returned string to avoid a memory leak.</p> <h2>ERRORS</h2>
<p>On error &quot;NULL&quot; is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_EXPORT_NAME 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_get_canonical_export_name</b>(3), <b>nbd_set_export_name</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
