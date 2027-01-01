---
title: "nbd_aio_is_processing(3)"
name: "nbd_aio_is_processing"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_is_processing/"
description: "nbd_aio_is_processing – check if the connection is processing a command"
---

<p>nbd_aio_is_processing – check if the connection is processing a command</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_aio_is_processing (
       struct nbd_handle *h
     );</code></pre><h2>DESCRIPTION</h2>
<p>Return true if this connection is connected to the NBD server, the handshake has completed, and the connection is processing commands (either writing out a request or reading a reply).</p>
<p>Note the ready state (<b>nbd_aio_is_ready</b>(3)) is not included. In the ready state commands may be <i>in flight</i> (the <i>server</i> is processing them), but libnbd is not processing them.</p> <h2>RETURN VALUE</h2>
<p>This call returns a boolean value.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_IS_PROCESSING 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_is_ready</b>(3), <b>nbd_create</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
