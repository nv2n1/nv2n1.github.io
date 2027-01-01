---
title: "nbd_set_private_data(3)"
name: "nbd_set_private_data"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_private_data/"
description: "nbd_set_private_data – set the per-handle private data"
---

<p>nbd_set_private_data – set the per-handle private data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 uintptr_t nbd_set_private_data (
             struct nbd_handle *h, uintptr_t private_data
           );</code></pre><h2>DESCRIPTION</h2>
<p>Handles contain a private data field for applications to use for any purpose. This function sets the value of this field and returns the old value (or 0 if it was not previously set).</p>
<p>When calling libnbd from C, the type of this field is &quot;uintptr_t&quot; so it can be used to store an unsigned integer or a pointer.</p>
<p>In non-C bindings it can be used to store an unsigned integer.</p>
<p>Libnbd does not use or interpret the value at all (except to return it when you call <b>nbd_get_private_data</b>(3)). In particular, if the value is a pointer then it is not freed when the handle is closed.</p> <h2>RETURN VALUE</h2>
<p>This call returns a &quot;uintptr_t&quot;.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.8.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_PRIVATE_DATA 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_private_data</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
