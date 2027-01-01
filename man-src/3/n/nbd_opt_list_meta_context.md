---
title: "nbd_opt_list_meta_context(3)"
name: "nbd_opt_list_meta_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_opt_list_meta_context/"
description: "nbd_opt_list_meta_context – list available meta contexts, using implicit query list"
---

<p>nbd_opt_list_meta_context – list available meta contexts, using implicit query list</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const char *name);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_context_callback;
 int nbd_opt_list_meta_context (
       struct nbd_handle *h,
       nbd_context_callback context_callback
     );</code></pre><h2>DESCRIPTION</h2>
<p>Request that the server list available meta contexts associated with the export previously specified by the most recent <b>nbd_set_export_name</b>(3) or <b>nbd_connect_uri</b>(3), and with a list of queries from prior calls to <b>nbd_add_meta_context</b>(3) (see <b>nbd_opt_list_meta_context_queries</b>(3) if you want to supply an explicit query list instead). This can only be used if <b>nbd_set_opt_mode</b>(3) enabled option mode.</p>
<p>The NBD protocol allows a client to decide how many queries to ask the server. Rather than taking that list of queries as a parameter to this function, libnbd reuses the current list of requested meta contexts as set by <b>nbd_add_meta_context</b>(3); you can use <b>nbd_clear_meta_contexts</b>(3) to set up a different list of queries. When the list is empty, a server will typically reply with all contexts that it supports; when the list is non-empty, the server will reply only with supported contexts that match the client's request. Note that a reply by the server might be encoded to represent several feasible contexts within one string, rather than multiple strings per actual context name that would actually succeed during <b>nbd_opt_go</b>(3); so it is still necessary to use <b>nbd_can_meta_context</b>(3) after connecting to see which contexts are actually supported.</p>
<p>The &quot;context&quot; function is called once per server reply, with any &quot;user_data&quot; passed to this function, and with &quot;name&quot; supplied by the server. Remember that it is not safe to call <b>nbd_add_meta_context</b>(3) from within the context of the callback function; rather, your code must copy any &quot;name&quot; needed for later use after this function completes. At present, the return value of the callback is ignored, although a return of -1 should be avoided.</p>
<p>For convenience, when this function succeeds, it returns the number of replies returned by the server.</p>
<p>Not all servers understand this request, and even when it is understood, the server might intentionally send an empty list because it does not support the requested context, or may encounter a failure after delivering partial results. Thus, this function may succeed even when no contexts are reported, or may fail but have a non-empty list. Likewise, the NBD protocol does not specify an upper bound for the number of replies that might be advertised, so client code should be aware that a server may send a lengthy list.</p> <h2>RETURN VALUE</h2>
<p>This call returns an integer ≥ 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_opt_list_meta_context can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ❌ error                │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.6.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_OPT_LIST_META_CONTEXT 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_add_meta_context</b>(3), <b>nbd_aio_opt_list_meta_context</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_clear_meta_contexts</b>(3), <b>nbd_connect_uri</b>(3), <b>nbd_create</b>(3), <b>nbd_opt_go</b>(3), <b>nbd_opt_list_meta_context_queries</b>(3), <b>nbd_opt_set_meta_context</b>(3), <b>nbd_set_export_name</b>(3), <b>nbd_set_opt_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
