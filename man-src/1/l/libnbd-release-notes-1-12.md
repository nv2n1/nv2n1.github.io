---
title: "libnbd-release-notes-1.12(1)"
name: "libnbd-release-notes-1-12"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-12/"
description: "libnbd-release-notes-1.12 – release notes for libnbd 1.12"
---

<p>libnbd-release-notes-1.12 – release notes for libnbd 1.12</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.12. This describes the major changes since 1.10.</p>
<p>libnbd 1.12.0 was released on <b>24 February 2022</b>.</p> <h3>Security</h3>
<dl> 
<dt>CVE-2022-0485</dt> 
<dd>Silent data corruption when using <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1). <p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2022-February/msg00104.html</p> </dd>
</dl>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<dl> 
<dt>get_pread_initialize</dt> 
 
<dt>set_pread_initialize</dt> 
<dd>Control whether libnbd clears the pread buffer to avoid leaking memory contents if the client does not properly handle errors. These were added as part of the fix for CVE-2022-0485 (Eric Blake).</dd> 
<dt>get_request_block_size</dt> 
 
<dt>set_request_block_size</dt> 
<dd>Control whether libnbd requests block size constraints from the server during negotiation (Eric Blake).</dd>
</dl> <h3>Enhancements to existing APIs</h3>
<p>Error messages about incorrect URIs in <b>nbd_connect_uri</b>(3) have been improved to make common mistakes clearer for the user.</p> <h3>Tools</h3>
<p>New syntax: &quot;nbdinfo [ CMD ... ]&quot; allowing you to query the properties of an NBD server directly.</p>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) new <i>--queue-size</i> option to control the maximum size of the internal buffer (Nir Soffer).</p>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) now names the source and destination handles to make it easier to understand debug output.</p> <h3>Tests</h3>
<p>Adopt libvirt-ci's <i>ci/gitlab.yml</i> (Martin Kletzander).</p>
<p>Fix the OCaml extents example (thanks Laszlo Ersek).</p>
<p>Golang benchmarks were added to the test suite (Nir Soffer).</p>
<p>The large <i>tests/errors.c</i> test was split into about a dozen separate tests. Also this adds a new test for checking server-side block size constraint error policy which was missing before.</p> <h3>Other improvements and bug fixes</h3>
<p>New OCaml &quot;NBD.with_handle&quot; helper which ensures that &quot;NBD.close&quot; is always called even if the inner code throws an exception.</p>
<p>The OCaml bindings now consistently use the correct types for buffer sizes everywhere (Laszlo Ersek).</p>
<p>Several improvements and fixes to the golang bindings and tests. The golang bindings have been relicensed to LGPLv2+ like the rest of the library and are now published as a golang module at https://libguestfs.org/libnbd (Nir Soffer).</p>
<p>The Python bindings no longer crash if you pass &quot;None&quot; in place of a buffer parameter. In addition some memory leaks were fixed (Eric Blake).</p>
<p>Various memory leaks have been fixed when using the optional strict_mode settings (Eric Blake).</p>
<p>The performance of the internal vector library has been improved greatly and overflow is now handled correctly (Nir Soffer, Laszlo Ersek and Eric Blake).</p>
<p>Add &quot;simple_copy&quot; and &quot;aio_copy&quot; Golang examples (Nir Soffer).</p>
<p>Error handling was reviewed and fixed across many of the example programs and documentation (Eric Blake, Nir Soffer).</p>
<p>Simplify and optimize handling of the extents callback in Golang (Nir Soffer).</p>
<p>Golang AioBuffer was enhanced, making it safer to use, faster and adding documentation (Nir Soffer).</p> <h3>Documentation</h3>
<p>Document the limits on lengths and sizes of parameters to various APIs (Eric Blake).</p> <h3>Build</h3>
<p>You can now build programs that use the OCaml bindings of libnbd against the libnbd build directory instead of requiring libnbd to be installed (Laszlo Ersek).</p>
<p>Compatibility with OCaml 4.13.</p>
<p>Line locations in the state machine should be more accurate when stepping through with a debugger like gdb.</p>
<p><i>.editorconfig</i> file can be used to help code formatting, see https://editorconfig.org/ (Nir Soffer, Eric Blake).</p>
<p>&quot;MIN&quot; and &quot;MAX&quot; macros can be nested (thanks Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Eric Blake</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Martin Kletzander</dt> 
 
<dt>Nir Soffer</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
