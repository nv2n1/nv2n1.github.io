---
title: "nbd_aio_opt_list(3)"
name: "nbd_aio_opt_list"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_opt_list/"
description: "nbd_aio_opt_list – request the server to list all exports during negotiation"
---

<p>nbd_aio_opt_list – request the server to list all exports during negotiation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const char *name,
                    const char *description);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_list_callback;
 typedef struct {
   int (*callback) (void *user_data, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_completion_callback;
 int nbd_aio_opt_list (
       struct nbd_handle *h,
       nbd_list_callback list_callback,
       nbd_completion_callback completion_callback
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server list all exports that it supports. This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode.</p>
<p>To determine when the request completes, wait for <b>nbd_aio_is_connecting</b>(3) to return false. Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in <b>libnbd</b>(3), except that it is automatically retired regardless of return value. Note that detecting whether the server returns an error (as is done by the return value of the synchronous counterpart) is only possible with a completion callback.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_opt_list can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_OPT_LIST 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_is_connecting</b>(3), <b>nbd_create</b>(3), <b>nbd_opt_list</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
