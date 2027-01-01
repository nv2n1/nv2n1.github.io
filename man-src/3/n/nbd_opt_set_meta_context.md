---
title: "nbd_opt_set_meta_context(3)"
name: "nbd_opt_set_meta_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_set_meta_context/"
description: "nbd_opt_set_meta_context – select specific meta contexts, using implicit query list"
---

<p>nbd_opt_set_meta_context – select specific meta contexts, using implicit query list</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const char *name);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_context_callback;
 int nbd_opt_set_meta_context (
       struct nbd_handle *h,
       nbd_context_callback context_callback
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server supply all recognized meta contexts registered through prior calls to <b>nbd_add_meta_context</b>(3), in conjunction with the export previously specified by the most recent <b>nbd_set_export_name</b>(3) or <b>nbd_connect_uri</b>(3). This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode. Normally, this function is redundant, as <b>nbd_opt_go</b>(3) automatically does the same task if structured replies or extended headers have already been negotiated. But manual control over meta context requests can be useful for fine-grained testing of how a server handles unusual negotiation sequences. Often, use of this function is coupled with <b>nbd_set_request_meta_context</b>(3) to bypass the automatic context request normally performed by <b>nbd_opt_go</b>(3).</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. Rather than taking that list of queries as a parameter to this function, libnbd reuses the current list of requested meta contexts as set by <b>nbd_add_meta_context</b>(3); you can use <b>nbd_clear_meta_contexts</b>(3) to set up a different list of queries (see <b>nbd_opt_set_meta_context_queries</b>(3) to pass an explicit list of contexts instead). Since this function is primarily designed for testing servers, libnbd does not prevent the use of this function on an empty list or when <b>nbd_set_request_structured_replies</b>(3) has disabled structured replies, in order to see how a server behaves.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Additionally, each server name will remain visible through <b>nbd_can_meta_context</b>(3) until the next attempt at <b>nbd_set_export_name</b>(3) or <b>nbd_opt_set_meta_context</b>(3), as well as <b>nbd_opt_go</b>(3) or <b>nbd_opt_info</b>(3) that trigger an automatic meta context request. Remember that it is not safe to call any &quot;nbd_*&quot; APIs from within the context of the callback function. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list.</p> <h2>RETURN VALUE</h2>
<p>This call returns an integer ≥ 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_set_meta_context can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.16.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_SET_META_CONTEXT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_aio_opt_set_meta_context</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_clear_meta_contexts</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_opt_list_meta_context</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_opt_set_meta_context_queries</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_opt_mode</b>(3), <b>nbd_set_request_meta_context</b>(3), <b>nbd_set_request_structured_replies</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
