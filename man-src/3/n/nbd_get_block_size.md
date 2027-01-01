---
title: "nbd_get_block_size(3)"
name: "nbd_get_block_size"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd_get_block_size/"
description: "nbd_get_block_size – return a specific server block size constraint"
---

<p>nbd_get_block_size – return a specific server block size constraint</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;libnbd.h&gt;
 int64_t nbd_get_block_size (
           struct nbd_handle *h, int size_type
         );</code></pre><h2>DESCRIPTION</h2>
<p>Returns a specific block size constraint advertised by the server. If zero is returned it means the server did not advertise a constraint.</p>
<p>Constraints are hints. Servers differ in their behaviour as to whether they enforce constraints or not.</p>
<p>The &quot;size_type&quot; parameter selects which constraint to read. It can be one of:</p>
<dl> 
<dt>&quot;LIBNBD_SIZE_MINIMUM&quot; = 0</dt> 
<dd>If non-zero, this will be a power of 2 between 1 and 64k; any client request that is not aligned in length or offset to this size is likely to fail with &quot;EINVAL&quot;. The image size will generally also be a multiple of this value (if not, the final few bytes are inaccessible while obeying alignment constraints). <p>If zero (meaning no information was returned by the server), it is safest to assume a minimum block size of 512, although many servers support a minimum block size of 1.</p> <p>If the server provides a constraint, then libnbd defaults to honoring that constraint client-side unless &quot;LIBNBD_STRICT_ALIGN&quot; is cleared in nbd_set_strict_mode(3).</p> </dd> 
<dt>&quot;LIBNBD_SIZE_PREFERRED&quot; = 1</dt> 
<dd>If non-zero, this is a power of 2 representing the preferred size for efficient I/O. Smaller requests may incur overhead such as read-modify-write cycles that will not be present when using I/O that is a multiple of this value. This value may be larger than the size of the export. <p>If zero (meaning no information was returned by the server), using 4k as a preferred block size tends to give decent performance.</p> </dd> 
<dt>&quot;LIBNBD_SIZE_MAXIMUM&quot; = 2</dt> 
<dd>If non-zero, this represents the maximum length that the server is willing to handle during <b>nbd_pread</b>(3) or <b>nbd_pwrite</b>(3). Other functions like <b>nbd_zero</b>(3) may still be able to use larger sizes. Note that this function returns what the server advertised, but libnbd itself imposes a maximum of 64M. <p>If zero (meaning no information was returned by the server), some NBD servers will abruptly disconnect if a transaction sends or receives more than 32M of data.</p> </dd> 
<dt>&quot;LIBNBD_SIZE_PAYLOAD&quot; = 3</dt> 
<dd>This value is not advertised by the server, but rather represents the maximum outgoing payload size for a given connection that libnbd will enforce unless &quot;LIBNBD_STRICT_PAYLOAD&quot; is cleared in nbd_set_strict_mode(3). It is always non-zero: never smaller than 1M, never larger than 64M, and matches &quot;LIBNBD_SIZE_MAXIMUM&quot; when possible.</dd>
</dl>
<p>Future NBD extensions may result in additional &quot;size_type&quot; values. Note that by default, libnbd requests all available block sizes, but that a server may differ in what sizes it chooses to report if <b>nbd_set_request_block_size</b>(3) alters whether the client requests sizes.</p>
<p>This call does not block, because it returns data that is saved in the handle from the NBD protocol handshake.</p> <h2>RETURN VALUE</h2>
<p>This call returns a 64 bit signed integer ≥ 0.</p> <h2>ERRORS</h2>
<p>On error -1 is returned.</p>
<p>Refer to &quot;ERROR HANDLING&quot; in <b>libnbd</b>(3) for how to get further details of the error.</p>
<p>The following parameters must not be NULL: &quot;h&quot;. For more information see &quot;Non-NULL parameters&quot; in <b>libnbd</b>(3).</p> <h2>HANDLE STATE</h2>
<p>nbd_get_block_size can be called when the handle is in the following states:</p>

<pre> ┌─────────────────────────────────────┬─────────────────────────┐
 │ Handle created, before connecting   │ ❌ error                │
 │ Connecting                          │ ❌ error                │
 │ Connecting &amp; handshaking (opt_mode) │ ✅ allowed              │
 │ Connected to the server             │ ✅ allowed              │
 │ Connection shut down                │ ✅ allowed              │
 │ Handle dead                         │ ❌ error                │
 └─────────────────────────────────────┴─────────────────────────┘
</pre> <h2>VERSION</h2>
<p>This function first appeared in libnbd 1.4.</p>
<p>If you need to test if this function is available at compile time check if the following macro is defined:</p>

<pre> #define LIBNBD_HAVE_NBD_GET_BLOCK_SIZE 1
</pre> <h2>SEE ALSO</h2>
<p><b>nbd_create</b>(3), <b>nbd_get_protocol</b>(3), <b>nbd_get_size</b>(3), <b>nbd_opt_info</b>(3), <b>nbd_pread</b>(3), <b>nbd_pwrite</b>(3), <b>nbd_set_request_block_size</b>(3), <b>nbd_zero</b>(3), <b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
