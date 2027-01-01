---
title: "nbd_aio_peek_command_completed(3)"
name: "nbd_aio_peek_command_completed"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_peek_command_completed/"
description: "nbd_aio_peek_command_completed – check if any command has completed"
---

<p>nbd_aio_peek_command_completed – check if any command has completed</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int64_t nbd_aio_peek_command_completed (
           struct nbd_handle *h
         );</code></pre><h2>DESCRIPTION</h2>
<p>Return the unique positive 64 bit cookie of the first non-retired but completed command, 0 if there are in-flight commands but none of them are awaiting retirement, or -1 on error including when there are no in-flight commands. Any cookie returned by this function must still be passed to <b>nbd_aio_command_completed</b>(3) to actually retire the command and learn whether the command was successful.</p> <h2>RETURN VALUE</h2>
<p>This call returns a 64 bit signed integer ≥ 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_PEEK_COMMAND_COMPLETED 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_command_completed</b>(3), <b>nbd_create</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
