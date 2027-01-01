---
title: "nbd_get_version_extra(3)"
name: "nbd_get_version_extra"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_version_extra/"
description: "nbd_get_version_extra – return the extra version of the library"
---

<p>nbd_get_version_extra – return the extra version of the library</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 const char * nbd_get_version_extra (
                struct nbd_handle *h
              );</code></pre><h2>DESCRIPTION</h2>
<p>Return the extra version of libnbd. This is a freeform string which is set at package build time using:</p>

<pre> ./configure --with-extra=&quot;...&quot;
</pre>
<p>and it intended to be used by downstream packagers (eg. Linux distributions) to convey extra version information, such as the precise version of the libnbd RPM, &quot;.deb&quot; etc.</p>
<p>The string may be &quot;&quot;, indicating that no extra version information is available, or that this is an upstream build of libnbd.</p> <h2>RETURN VALUE</h2>
<p>This call returns a statically allocated string, valid for the lifetime of the process or until libnbd is unloaded by <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). You <b>must not</b> try to free the string.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.24.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_VERSION_EXTRA 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_package_name</b>(3), <b>nbd_get_version_extra</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
