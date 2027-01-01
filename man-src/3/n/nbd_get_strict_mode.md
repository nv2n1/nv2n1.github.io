---
title: "nbd_get_strict_mode(3)"
name: "nbd_get_strict_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_strict_mode/"
description: "nbd_get_strict_mode – see which strictness flags are in effect"
---

<p>nbd_get_strict_mode – see which strictness flags are in effect</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 uint32_t nbd_get_strict_mode (
            struct nbd_handle *h
          );</code></pre><h2>DESCRIPTION</h2>
<p>Return flags indicating which protocol strictness items are being enforced locally by libnbd rather than the server. The return value from a newer library version may include bits that were undefined at the time of compilation.</p> <h2>RETURN VALUE</h2>
<p>This call returns a bitmask of LIBNBD_STRICT_* values.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.6.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_STRICT_MODE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
