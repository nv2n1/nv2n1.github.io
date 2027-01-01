---
title: "nbd_set_pread_initialize(3)"
name: "nbd_set_pread_initialize"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_pread_initialize/"
description: "nbd_set_pread_initialize – control whether libnbd pre-initializes read buffers"
---

<p>nbd_set_pread_initialize – control whether libnbd pre-initializes read buffers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_set_pread_initialize (
       struct nbd_handle *h, bool request
     );</code></pre><h2>DESCRIPTION</h2>
<p>By default, libnbd will pre-initialize the contents of a buffer passed to calls such as <b>nbd_pread</b>(3) to all zeroes prior to checking for any other errors, so that even if a client application passed in an uninitialized buffer but fails to check for errors, it will not result in a potential security risk caused by an accidental leak of prior heap contents (see CVE-2022-0485 in <b>libnbd-security</b>(3) for an example of a security hole in an application built against an earlier version of libnbd that lacked consistent pre-initialization). However, for a client application that has audited that an uninitialized buffer is never dereferenced, or which performs its own pre-initialization, libnbd's sanitization efforts merely pessimize performance (although the time spent in pre-initialization may pale in comparison to time spent waiting on network packets).</p>
<p>Calling this function with &quot;request&quot; set to false tells libnbd to skip the buffer initialization step in read commands.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.12.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_PREAD_INITIALIZE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_pread</b>(3), <b>nbd_aio_pread_structured</b>(3), <b>nbd_create</b>(3), <b>nbd_get_pread_initialize</b>(3), <b>nbd_pread</b>(3), <b>nbd_pread_structured</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
