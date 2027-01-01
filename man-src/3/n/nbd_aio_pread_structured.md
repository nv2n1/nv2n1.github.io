---
title: "nbd_aio_pread_structured(3)"
name: "nbd_aio_pread_structured"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_aio_pread_structured/"
description: "nbd_aio_pread_structured – read from the NBD server"
---

<p>nbd_aio_pread_structured – read from the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const void *subbuf,
                    size_t count, uint64_t offset,
                    unsigned status, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_chunk_callback;
 typedef struct {
   int (*callback) (void *user_data, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_completion_callback;
 int64_t nbd_aio_pread_structured (
           struct nbd_handle *h, void *buf, size_t count,
           uint64_t offset,
           nbd_chunk_callback chunk_callback,
           nbd_completion_callback completion_callback,
           uint32_t flags
         );</code></pre><h2>DESCRIPTION</h2>
<p>Issue a read command to the NBD server.</p>
<p>To check if the command completed, call <b>nbd_aio_command_completed</b>(3). Or supply the optional &quot;completion_callback&quot; which will be invoked as described in &quot;Completion callbacks&quot; in <b>libnbd</b>(3).</p>
<p>Note that you must ensure &quot;buf&quot; is valid until the command has completed. Furthermore, if the &quot;error&quot; parameter to &quot;completion_callback&quot; is set or if <b>nbd_aio_command_completed</b>(3) reports failure, and if <b>nbd_get_pread_initialize</b>(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If <b>nbd_get_pread_initialize</b>(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>Other parameters behave as documented in <b>nbd_pread_structured</b>(3).</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>This call returns the 64 bit cookie of the command. The cookie is ≥ 1. Cookies are unique (per libnbd handle, not globally).</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;buf&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_aio_pread_structured can be called when the handle is in the following state:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ❌ error                │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ❌ error                │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.0.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_AIO_PREAD_STRUCTURED 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_command_completed</b>(3), <b>nbd_aio_pread</b>(3), <b>nbd_create</b>(3), <b>nbd_get_pread_initialize</b>(3), <b>nbd_pread_structured</b>(3), <b>nbd_set_pread_initialize</b>(3), <b>nbd_set_strict_mode</b>(3), &quot;Issuing asynchronous commands&quot; in <b>libnbd</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
