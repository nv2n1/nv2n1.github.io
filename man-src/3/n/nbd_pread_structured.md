---
title: "nbd_pread_structured(3)"
name: "nbd_pread_structured"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_pread_structured/"
description: "nbd_pread_structured – read from the NBD server"
---

<p>nbd_pread_structured – read from the NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 typedef struct {
   int (*callback) (void *user_data, const void *subbuf,
                    size_t count, uint64_t offset,
                    unsigned status, int *error);
   void *user_data;
   void (*free) (void *user_data);
 } nbd_chunk_callback;
 int nbd_pread_structured (
       struct nbd_handle *h, void *buf, size_t count,
       uint64_t offset, nbd_chunk_callback chunk_callback,
       uint32_t flags
     );</code></pre><h2>DESCRIPTION</h2>
<p>Issue a read command to the NBD server for the range starting at &quot;offset&quot; and ending at &quot;offset&quot; + &quot;count&quot; - 1. The server's response may be subdivided into chunks which may arrive out of order before reassembly into the original buffer; the &quot;chunk&quot; callback is used for notification after each chunk arrives, and may perform additional sanity checking on the server's reply. The callback cannot call &quot;nbd_*&quot; APIs on the same handle since it holds the handle lock and will cause a deadlock. If the callback returns -1, and no earlier error has been detected, then the overall read command will fail with any non-zero value stored into the callback's &quot;error&quot; parameter (with a default of &quot;EPROTO&quot;); but any further chunks will still invoke the callback.</p>
<p>The &quot;chunk&quot; function is called once per chunk of data received, with the &quot;user_data&quot; passed to this function. The &quot;subbuf&quot; and &quot;count&quot; parameters represent the subset of the original buffer which has just been populated by results from the server (in C, &quot;subbuf&quot; always points within the original &quot;buf&quot;; but this guarantee may not extend to other language bindings). The &quot;offset&quot; parameter represents the absolute offset at which &quot;subbuf&quot; begins within the image (note that this is not the relative offset of &quot;subbuf&quot; within the original buffer &quot;buf&quot;). Changes to &quot;error&quot; on output are ignored unless the callback fails. The input meaning of the &quot;error&quot; parameter is controlled by the &quot;status&quot; parameter, which is one of</p>
<dl> 
<dt>&quot;LIBNBD_READ_DATA&quot; = 1</dt> 
<dd>&quot;subbuf&quot; was populated with &quot;count&quot; bytes of data. On input, &quot;error&quot; contains the errno value of any earlier detected error, or zero.</dd> 
<dt>&quot;LIBNBD_READ_HOLE&quot; = 2</dt> 
<dd>&quot;subbuf&quot; represents a hole, and contains &quot;count&quot; NUL bytes. On input, &quot;error&quot; contains the errno value of any earlier detected error, or zero.</dd> 
<dt>&quot;LIBNBD_READ_ERROR&quot; = 3</dt> 
<dd>&quot;count&quot; is 0, so &quot;subbuf&quot; is unusable. On input, &quot;error&quot; contains the errno value reported by the server as occurring while reading that &quot;offset&quot;, regardless if any earlier error has been detected.</dd>
</dl>
<p>Future NBD extensions may permit other values for &quot;status&quot;, but those will not be returned to a client that has not opted in to requesting such extensions. If the server is non-compliant, it is possible for the &quot;chunk&quot; function to be called more times than you expect or with &quot;count&quot; 0 for &quot;LIBNBD_READ_DATA&quot; or &quot;LIBNBD_READ_HOLE&quot;. It is also possible that the &quot;chunk&quot; function is not called at all (in particular, &quot;LIBNBD_READ_ERROR&quot; is used only when an error is associated with a particular offset, and not when the server reports a generic error), but you are guaranteed that the callback was called at least once if the overall read succeeds. Libnbd does not validate that the server obeyed the requirement that a read call must not have overlapping chunks and must not succeed without enough chunks to cover the entire request.</p>
<p>Note that libnbd currently enforces a maximum read buffer of 64MiB, even if the server would permit a larger buffer in a single transaction; attempts to exceed this will result in an &quot;ERANGE&quot; error. The server may enforce a smaller limit, which can be learned with <b>nbd_get_block_size</b>(3).</p>
<p>The &quot;flags&quot; parameter may be 0 for no flags, or may contain &quot;LIBNBD_CMD_FLAG_DF&quot; meaning that the server should not reply with more than one fragment (if that is supported - some servers cannot do this, see <b>nbd_can_df</b>(3)). Libnbd does not validate that the server actually obeys the flag.</p>
<p>Note that if this command fails, and <b>nbd_get_pread_initialize</b>(3) returns true, then libnbd sanitized &quot;buf&quot;, but it is unspecified whether the contents of &quot;buf&quot; will read as zero or as partial results from the server. If <b>nbd_get_pread_initialize</b>(3) returns false, then libnbd did not sanitize &quot;buf&quot;, and the contents are undefined on failure.</p>
<p>By default, libnbd will reject attempts to use this function with parameters that are likely to result in server failure, such as requesting an unknown command flag. The <b>nbd_set_strict_mode</b>(3) function can be used to alter which scenarios should await a server reply rather than failing fast.</p> <h2>RETURN VALUE</h2>
<p>If the call is successful the function returns 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;, &quot;buf&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_pread_structured can be called when the handle is in the following state:</p>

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

<pre> #define LIBNBD_HAVE_NBD_PREAD_STRUCTURED 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_aio_pread_structured</b>(3), <b>nbd_can_df</b>(3), <b>nbd_create</b>(3), <b>nbd_get_block_size</b>(3), <b>nbd_get_pread_initialize</b>(3), <b>nbd_pread</b>(3), <b>nbd_set_pread_initialize</b>(3), <b>nbd_set_request_block_size</b>(3), <b>nbd_set_strict_mode</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
