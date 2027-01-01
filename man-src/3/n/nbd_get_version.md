---
title: "nbd_get_version(3)"
name: "nbd_get_version"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_version/"
description: "nbd_get_version – return the version of the library"
---

<p>nbd_get_version – return the version of the library</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 const char * nbd_get_version (
                struct nbd_handle *h
              );</code></pre><h2>DESCRIPTION</h2>
<p>Return the version of libnbd. This is returned as a string in the form &quot;major.minor.release&quot; where each of major, minor and release is a small positive integer. For example:</p>

<pre>     minor
       ↓
    &quot;1.0.3&quot;
     ↑   ↑
 major   release
</pre>
<dl> 
<dt>major = 0</dt> 
<dd>The major number was 0 for the early experimental versions of libnbd where we still had an unstable API.</dd> 
<dt>major = 1</dt> 
<dd>The major number is 1 for the versions of libnbd with a long-term stable API and ABI. It is not anticipated that major will be any number other than 1.</dd> 
<dt>minor = 0, 2, ... (even)</dt> 
<dd>The minor number is even for stable releases.</dd> 
<dt>minor = 1, 3, ... (odd)</dt> 
<dd>The minor number is odd for development versions. Note that new APIs added in a development version remain experimental and subject to change in that branch until they appear in a stable release.</dd> 
<dt>release</dt> 
<dd>The release number is incremented for each release along a particular branch.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This call returns a statically allocated string, valid for the lifetime of the process or until libnbd is unloaded by <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3). You <b>must not</b> try to free the string.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_VERSION 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_package_name</b>(3), <b>nbd_get_version_extra</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
