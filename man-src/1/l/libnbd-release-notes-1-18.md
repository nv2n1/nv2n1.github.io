---
title: "libnbd-release-notes-1.18(1)"
name: "libnbd-release-notes-1-18"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-18/"
description: "libnbd-release-notes-1.18 – release notes for libnbd 1.18"
---

<p>libnbd-release-notes-1.18 – release notes for libnbd 1.18</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.18. This describes the major changes since 1.16.</p>
<p>libnbd 1.18.0 was released on <b>27 September 2023</b>.</p> <h3>Security</h3>
<p>Eric Blake found a case where a server could cause libnbd to crash, although not in the normal libnbd configuration. For more information see the announcement here: https://listman.redhat.com/archives/libguestfs/2023-July/032035.html</p>
<p>Eric Blake found an issue with <b>nbd_get_size</b>(3) where a server that returns a size &gt; (uint64_t)INT64_MAX and &lt; (uint64_t)-1 would cause nbd_get_size to return a negative number (which is not -1 and so callers may or may not treat it as an error). While no client code in libnbd itself is affected by this, it could affect external clients. libnbd ≥ 1.16.5 now returns an error (-1) and sets nbd_get_errno to &quot;EOVERFLOW&quot; in this case. This was assigned CVE-2023-5215 (low severity). See the announcement here: https://listman.redhat.com/archives/libguestfs/2023-September/032711.html</p>
<p>During routine fuzzing we found several security problems which had been introduced during this development cycle and have subsequently been fixed. Stable (even numbered) releases of libnbd should not be vulnerable; do not use the development (odd numbered) releases in production.</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<dl> 
<dt><b>nbd_block_status_64</b>(3)</dt> 
 
<dt><b>nbd_aio_block_status_64</b>(3)</dt> 
<dd>Make a 64 bit block status request, see &quot;Protocol&quot; below (Eric Blake).</dd> 
<dt><b>nbd_block_status_filter</b>(3)</dt> 
 
<dt><b>nbd_aio_block_status_filter</b>(3)</dt> 
<dd>Send filtered block status command, see &quot;Protocol&quot; below (Eric Blake).</dd> 
<dt><b>nbd_can_block_status_payload</b>(3)</dt> 
<dd>Find out if the server supports filtered block status command (Eric Blake).</dd> 
<dt><b>nbd_set_request_extended_headers</b>(3)</dt> 
 
<dt><b>nbd_get_request_extended_headers</b>(3)</dt> 
 
<dt><b>nbd_get_extended_headers_negotiated</b>(3)</dt> 
 
<dt><b>nbd_opt_extended_headers</b>(3)</dt> 
 
<dt><b>nbd_aio_opt_extended_headers</b>(3)</dt> 
<dd>Set/get whether we request extended headers from the server, and find out if we negotiated extended headers, see &quot;Protocol&quot; below (Eric Blake).</dd>
</dl> <h3>Enhancements to existing APIs</h3>
<p>&quot;qemu:&quot; meta-context constants (eg. &quot;qemu:dirty-bitmap&quot; as &quot;LIBNBD_CONTEXT_QEMU_DIRTY_BITMAP&quot;) are now available through the C, Golang, OCaml and Python language bindings (Eric Blake).</p>
<p><b>nbd_shutdown</b>(3) now works correctly when in opt mode (Eric Blake).</p>
<p><b>nbd_set_strict_mode</b>(3) adds &quot;LIBNBD_STRICT_AUTO_FLAG&quot; which allows the client to test how servers behave when the payload length flag is adjusted (Eric Blake).</p> <h3>Protocol</h3>
<p>libnbd now supports NBD 64 bit &quot;extended headers&quot; and extent sizes. In practice this allows certain requests such as zeroing very large sections of the disk to be implemented much more efficiently, with servers that support this (Eric Blake).</p>
<p>libnbd now supports filtered block status requests (Eric Blake).</p> <h3>Tools</h3>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1), <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) and <b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1) have been expanded to use and report NBD 64 bit / extended header support when the server supports it (Eric Blake).</p>
<p>nbdinfo <i>--has</i> can be used as an alias for <i>--can</i>, eg. &quot;nbdinfo --has structured-reply URI&quot; (Eric Blake).</p>
<p>nbdinfo makes the export size output optional, for servers which send an oversized one (Eric Blake).</p>
<p>nbdcopy now supports &quot;human sizes&quot; for some parameters, eg. &quot;nbdcopy --request-size=1M ...&quot;.</p> <h3>Language bindings</h3>
<p>New Rust bindings. There is a basic API for ordinary use, and an asynch API implemented using Tokio. Rust ≥ 1.69 is required. (Tage Johansson, supported by sponsorship from Google Summer of Code 2023, additional review and fixes by Eric Blake).</p>
<p>OCaml 5 is now supported.</p>
<p>Golang 1.21 is now supported. The minimum version is now 1.17 (Eric Blake).</p>
<p>Use &quot;gofmt&quot; to format Golang bindings (Eric Blake).</p>
<p>Use &quot;unsafe.Slice&quot; when converting C arrays to Golang slices (Eric Blake).</p>
<p>All language bindings support NBD 64 bit / extended headers, and examples of how to use this feature are available (Eric Blake).</p> <h3>Tests</h3>
<p>Fix a couple of race conditions in tests where we did not fully consume stdin in <b><a href="/docs/linux/man/3-nbdkit-sh-plugin/">nbdkit-sh-plugin</a></b>(3) pwrite method (Eric Blake).</p>
<p>Fuzzing now disables client-side strictness checks, enabling a wider range of inputs to be fuzzed (Eric Blake).</p> <h3>Other improvements and bug fixes</h3>
<p>Consistently wrap source code at 80 columns (Laszlo Ersek).</p>
<p>Debug messages no longer print the very verbose state transitions inside the state machine as these are not usually useful. You can re-enable this by defining &quot;-DLIBNBD_STATE_VERBOSE=1&quot; at compile time.</p>
<p>Completion &quot;.callback&quot; methods are now always called exactly once, and documentation is clearer on when this happens (Eric Blake).</p> <h3>Documentation</h3>
<p>&quot;podwrapper&quot; has a new <i>--replace</i> parameter which makes it easier to use &quot;AC_SUBST&quot;-substitutions in documentation.</p> <h3>Build</h3>
<p>Automake's &quot;subdir-objects&quot; option is now used (Eric Blake).</p>
<p>Multiple, ongoing fixes to the CI tests (Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Tage Johansson</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
