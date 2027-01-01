---
title: "nbd_set_debug_callback(3)"
name: "nbd_set_debug_callback"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_set_debug_callback/"
description: "nbd_set_debug_callback – set the debug callback"
---

<p>nbd_set_debug_callback – set the debug callback</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const char *context,
                    const char *msg);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_debug_callback;
 int nbd_set_debug_callback (
       struct nbd_handle *h,
       nbd_debug_callback debug_callback
     );</code></pre><h2>DESCRIPTION</h2>
<p>Set the debug callback. This function is called when the library emits debug messages, when debugging is enabled on a handle. The callback parameters are &quot;user_data&quot; passed to this function, the name of the libnbd function emitting the debug message (&quot;context&quot;), and the message itself (&quot;msg&quot;). If no debug callback is set on a handle then messages are printed on &quot;stderr&quot;.</p>
<p>The callback should not call &quot;nbd_*&quot; APIs on the same handle since it can be called while holding the handle lock and will cause a deadlock.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_SET_DEBUG_CALLBACK 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
