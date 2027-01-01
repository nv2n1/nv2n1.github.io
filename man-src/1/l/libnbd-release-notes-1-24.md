---
title: "libnbd-release-notes-1.24(1)"
name: "libnbd-release-notes-1-24"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-24/"
description: "libnbd-release-notes-1.24 – release notes for libnbd 1.24"
---

<p>libnbd-release-notes-1.24 – release notes for libnbd 1.24</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.24. This describes the major changes since 1.22.</p>
<p>libnbd 1.24.0 was released on <b>16 December 2025</b>.</p> <h3>Security</h3>
<p>In <b>nbd_connect_uri</b>(3), and in several libnbd tools (for example, <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1)), when using nbd+ssh:// URIs, the hostname field was not adequately sanitized. A consequence is that an attacker who can control this field in the URI could run commands from libnbd. This issue affected libnbd ≥ 1.22. For more information see: https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/YZMBF3SJRWTRVT5L3KWSNHITFTRMQNTT/</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<p>New <b>nbd_get_version_extra</b>(3) returns the string passed to &quot;./configure --with-extra=&quot;...&quot;&quot;. This is intended to be used by downstream packagers.</p>
<p>New <b>nbd_get_handle_size</b>(3) which returns an estimate of the size of the handle in bytes. This is intended for use by garbage collected languages as a hint for when to free the handle.</p>
<p>New <b>nbd_get_tls_priority</b>(3) and <b>nbd_set_tls_priority</b>(3) which allow you to temporarily override the system TLS priority string.</p>
<p>New <b>nbd_set_uri_allow_tls_priority</b>(3) API which lets you enable the new &quot;?tls-priority=PRIORITY&quot; feature in NBD URIs (this is disabled by default).</p> <h3>Enhancements to existing APIs</h3>
<p>In <b>nbd_connect_uri</b>(3) nbd+ssh:// URIs, extra &quot;nbd-port&quot; and &quot;tls-username&quot; query parameters allow you to separately control the NBD TLS and SSH user/port. The new &quot;compress=true&quot; query parameter lets you enable SSH compression.</p>
<p>Also in nbd_connect_uri, the new &quot;tls-priority=PRIORITY&quot; parameter lets you override the TLS priority string (but this is not enabled by default, see previous section).</p> <h3>Protocol</h3>
<p>Post-Quantum Cryptography (PQC) ciphers and certificates for TLS connections are now fully supported. As part of this change multiple client certificates can now be loaded by the library. (Thanks Dan Berrange).</p> <h3>Tools</h3>
<p>New <b><a href="/docs/linux/man/1-nbddiscard/">nbddiscard</a></b>(1) and <b><a href="/docs/linux/man/1-nbdzero/">nbdzero</a></b>(1) tools which can be used to trim/discard, or zero, part or all of an NBD disk (additional features by Eric Blake).</p>
<p>New <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) <i>--blkhash</i> feature. This can calculate the blkhash (similar to a checksum) of the image as it is being copied (Nir Soffer, Vera Wu).</p>
<p>nbdcopy now obeys <i>--destination-is-zero</i> and <i>--allocated</i> options when running in synchronous mode (Nir Soffer).</p> <h3>Language bindings</h3>
<p>OCaml bindings now implement &quot;NBD.Buffer.is_zero&quot;</p>
<p>OCaml bindings now provide a better estimate of the size of the libnbd handle to the garbage collector, allowing it to — at least in theory — make better decisions on when to free the handle (thanks Kit-ty-kate).</p>
<p>Python bindings implement indexing and slicing of &quot;nbd.Buffer&quot;</p>
<p>Improve the automatic conversion of POD documentation to Rust documentation. Previously garbled mark-up will now be converted properly.</p> <h3>Tests</h3>
<p>Enhanced tests of the nbdcopy <i>--allocated</i> and <i>--destination-is-zero</i> options.</p>
<p>When running libnbd tests on ZFS, several tests would fail. They are now skipped (thanks Arsen Arsenović, Eric Blake).</p> <h3>Other improvements and bug fixes</h3>
<p>nbdcopy now gives a hard error if the Linux system call <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2) fails. This can happen for certain device I/O errors (thanks Eric Sandeen, Dave Chinner).</p>
<p>On macOS and Linux, set Unix domain socket buffer sizes for improved performance (Nir Soffer).</p>
<p>Fix several typos and spelling mistakes in the documentation (Eric Blake).</p> <h3>Documentation</h3>
<p>New <b>libnbd-python</b>(3) page which provides an introduction to the Python API. This information was previously scattered in a few places.</p> <h3>Build</h3>
<p>&quot;./configure --with-extra=&quot;...&quot;&quot; can be used by downstream packagers to add extra information to the <i>--version</i> output of tools, such as the version of the downstream package.</p>
<p>Colourize and improve the &quot;./configure&quot; output, if using a terminal.</p> <h3>Internals</h3>
<p>Copy new vector and string functions from nbdkit, including &quot;vector_uniq&quot;, &quot;vector_append_array&quot;, &quot;vector_insert_array&quot;, &quot;vector_remove_range&quot;, &quot;string_append_format&quot;.</p>
<p>Fix the memory allocation behaviour of the internal vector library, which should reduce memory usage in some situations (Eric Blake).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Christopher Byrne</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Nir Soffer</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
