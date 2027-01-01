---
title: "nbd_get_errno(3)"
name: "nbd_get_errno"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_errno/"
description: "nbd_create, nbd_close, nbd_get_error, nbd_get_errno – create libnbd handles and fetch errors"
---

<p>nbd_create, nbd_close, nbd_get_error, nbd_get_errno – create libnbd handles and fetch errors</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 struct nbd_handle *nbd;
 struct nbd_handle *nbd_create (void);
 void nbd_close (struct nbd_handle *nbd);
 const char *nbd_get_error (void);
 int nbd_get_errno (void);</code></pre><h2>DESCRIPTION</h2>
<p><b>struct nbd_handle</b> is an opaque structure which describes an NBD client handle and the connection to an NBD server.</p> <h3>Creating a libnbd handle</h3>
<p><b>nbd_create</b> creates a new handle. It returns a pointer to the opaque handle structure.</p>
<p>On error this returns &quot;NULL&quot;. See &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p> <h3>Closing a handle</h3>
<p><b>nbd_close</b> closes the handle, closing and freeing any associated resources.</p>
<p>The final status of any command that has not been retired (whether by <b>nbd_aio_command_completed</b>(3) or by a low-level completion callback returning 1) is lost.</p>
<p>This function is not safe to call while any other thread is still using any &quot;nbd_*&quot; API on the same handle. This function can block in the case where we wait for a subprocess (eg. one created with <b>nbd_connect_command</b>(3)).</p> <h3>Getting the latest error message in the thread</h3>
<p><b>nbd_get_error</b> returns the most recent error message in the current thread. The error message is only valid if called immediately after the failing call, from the same thread. The error string returned will be freed up next time any libnbd API is called from the same thread, so if you need to keep it you must make a copy.</p>
<p>This should never return &quot;NULL&quot; provided there was an error returned from the immediately preceding libnbd call in the current thread.</p>
<p><b>nbd_get_errno</b> returns the most recent &quot;errno&quot; in the current thread. Not all errors have corresponding errnos, so even if there has been an error this may return 0. Error codes are the standard ones from &quot;&lt;errno.h&gt;&quot;.</p>
<p>See &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for more discussion of how error handling works in libnbd.</p> <h2>EXAMPLE</h2>
<pre> #include &lt;libnbd.h&gt;
 main ()
 {
   struct nbd_handle *nbd;
   nbd = nbd_create ();
   if (nbd == NULL) {
     fprintf (stderr, &quot;%s\n&quot;, nbd_get_error ());
     nbd_close (nbd);
     exit (EXIT_FAILURE);
   }
   nbd_close (nbd);
   exit (EXIT_SUCCESS);
 }
</pre> <h2>VERSION</h2>
<p>These functions were all present in libnbd 1.0.</p> <h2>SEE ALSO</h2>
<p><b>nbd_shutdown</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
