---
title: "nbd_aio_get_fd(3)"
name: "nbd_aio_get_fd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_get_fd/"
description: "nbd_aio_get_fd – return file descriptor associated with this connection"
---

<p>nbd_aio_get_fd – return file descriptor associated with this connection</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_aio_get_fd (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>Return the underlying file descriptor associated with this connection. You can use this to check if the file descriptor is ready for reading or writing and call <b>nbd_aio_notify_read</b>(3) or <b>nbd_aio_notify_write</b>(3). See also <b>nbd_aio_get_direction</b>(3). Do not do anything else with the file descriptor.</p> <h2>RETURN VALUE</h2>
<p>This call returns a file descriptor.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_GET_FD 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_get_direction</b>(3), <b>nbd_aio_notify_read</b>(3), <b>nbd_aio_notify_write</b>(3), <b>nbd_create</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
