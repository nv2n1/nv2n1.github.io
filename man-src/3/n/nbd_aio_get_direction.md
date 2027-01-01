---
title: "nbd_aio_get_direction(3)"
name: "nbd_aio_get_direction"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_get_direction/"
description: "nbd_aio_get_direction – return the read or write direction"
---

<p>nbd_aio_get_direction – return the read or write direction</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 unsigned nbd_aio_get_direction (
            struct nbd_handle *h
          );</code></pre><h2>DESCRIPTION</h2>
<p>Return the current direction of this connection, which means whether we are next expecting to read data from the server, write data to the server, or both. It returns</p>
<dl> 
<dt>0</dt> 
<dd>We are not expected to interact with the server file descriptor from the current state. It is not worth attempting to use <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2); if the connection is not dead, then state machine progress must instead come from some other means such as <b>nbd_aio_connect</b>(3).</dd> 
<dt>&quot;LIBNBD_AIO_DIRECTION_READ&quot; = 1</dt> 
<dd>We are expected next to read from the server. If using <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) you would set &quot;events = POLLIN&quot;. If &quot;revents&quot; returns &quot;POLLIN&quot; or &quot;POLLHUP&quot; you would then call <b>nbd_aio_notify_read</b>(3). <p>Note that once libnbd reaches <b>nbd_aio_is_ready</b>(3), this direction is returned even when there are no commands in flight (see <b>nbd_aio_in_flight</b>(3)). In a single-threaded use of libnbd, it is not worth polling until after issuing a command, as otherwise the server will never wake up the poll. In a multi-threaded scenario, you can have one thread begin a polling loop prior to any commands, but any other thread that issues a command will need a way to kick the polling thread out of poll in case issuing the command changes the needed polling direction. Possible ways to do this include polling for activity on a pipe-to-self, or using <b><a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a></b>(3) to send a signal that is masked except during <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2).</p> </dd> 
<dt>&quot;LIBNBD_AIO_DIRECTION_WRITE&quot; = 2</dt> 
<dd>We are expected next to write to the server. If using <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) you would set &quot;events = POLLOUT&quot;. If &quot;revents&quot; returns &quot;POLLOUT&quot; you would then call <b>nbd_aio_notify_write</b>(3).</dd> 
<dt>&quot;LIBNBD_AIO_DIRECTION_BOTH&quot; = 3</dt> 
<dd>We are expected next to either read or write to the server. If using <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) you would set &quot;events = POLLIN|POLLOUT&quot;. If only one of &quot;POLLIN&quot; or &quot;POLLOUT&quot; is returned, then see above. However, if both are returned, it is better to call only <b>nbd_aio_notify_read</b>(3), as processing the server's reply may change the state of the connection and invalidate the need to write more commands.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This call returns a bitmask.</p> <h2>ERRORS</h2>
<p>This function does not fail.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_GET_DIRECTION 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_connect</b>(3), <b>nbd_aio_in_flight</b>(3), <b>nbd_aio_is_ready</b>(3), <b>nbd_aio_notify_read</b>(3), <b>nbd_aio_notify_write</b>(3), <b>nbd_create</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), <b><a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a></b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
