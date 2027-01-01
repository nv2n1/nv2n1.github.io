---
title: "nbd_aio_block_status_filter(3)"
name: "nbd_aio_block_status_filter"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_block_status_filter/"
description: "nbd_aio_block_status_filter – send filtered block status command to the NBD server"
---

<p>nbd_aio_block_status_filter – send filtered block status command to the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data,
                    const char *metacontext,
                    uint64_t offset, nbd_extent *entries,
                    size_t nr_entries, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_extent64_callback;
 typedef struct {
   int (*callback) (void *user_data, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_completion_callback;
 int64_t nbd_aio_block_status_filter (
           struct nbd_handle *h, uint64_t count,
           uint64_t offset, char **contexts,
           nbd_extent64_callback extent64_callback,
           nbd_completion_callback completion_callback,
           uint32_t flags
         );</code></pre><h2>DESCRIPTION</h2>
<p>Send a filtered block status command to the NBD server.</p>
<p>To check if the command completed, call <b>nbd_aio_command_completed</b>(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in <b>libnbd</b>(3).</p>
<p>Other parameters behave as documented in <b>nbd_block_status_filter</b>(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>This call returns the 64 bit cookie of the command. The cookie is ≥ 1. Cookies are unique (per libnbd handle, not globally).</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;contexts&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_block_status_filter can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.18.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_BLOCK_STATUS_FILTER 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_block_status_64</b>(3), <b>nbd_aio_command_completed</b>(3), <b>nbd_block_status_filter</b>(3), <b>nbd_can_block_status_payload</b>(3), <b>nbd_can_meta_context</b>(3), <b>nbd_create</b>(3), <b>nbd_set_strict_mode</b>(3), &quot;Issuing asynchronous commands&quot; in <b>libnbd</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
