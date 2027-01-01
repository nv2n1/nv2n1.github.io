---
title: "nbd_kill_subprocess(3)"
name: "nbd_kill_subprocess"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_kill_subprocess/"
description: "nbd_kill_subprocess – kill server running as a subprocess"
---

<p>nbd_kill_subprocess – kill server running as a subprocess</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int nbd_kill_subprocess (
       struct nbd_handle *h, int signum
     );</code></pre><h2>DESCRIPTION</h2>
<p>This call may be used to kill the server running as a subprocess that was previously created using <b>nbd_connect_command</b>(3). You do not need to use this call. It is only needed if the server does not exit when the socket is closed.</p>
<p>The &quot;signum&quot; parameter is the optional signal number to send (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)). If &quot;signum&quot; is 0 then &quot;SIGTERM&quot; is sent.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_KILL_SUBPROCESS 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_connect_command</b>(3), <b>nbd_create</b>(3), <b>nbd_get_subprocess_pid</b>(3), <b>libnbd</b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
