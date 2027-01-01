---
title: "libnbd-release-notes-1.20(1)"
name: "libnbd-release-notes-1-20"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-20/"
description: "libnbd-release-notes-1.20 – release notes for libnbd 1.20"
---

<p>libnbd-release-notes-1.20 – release notes for libnbd 1.20</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.20. This describes the major changes since 1.18.</p>
<p>libnbd 1.20.0 was released on <b>5 April 2024</b>.</p> <h3>Security</h3>
<p>Fuzzing found and Eric Blake fixed an assertion which could be triggered by connecting to a malicious server. This was assigned CVE-2023-5871 (low severity). See the announcement here: https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/5CRC7LRTN35WPZZ4BT6NAMH4JGMF47IK/</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>Enhancements to existing APIs</h3>
<p><b>nbd_connect_uri</b>(3) now correctly supports case insensitive URIs.</p> <h3>Protocol</h3>
<p>Improve interop with <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) which supports structured replies but not meta context (Eric Blake).</p> <h3>Tools</h3>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) adds support for <i>--isnt</i>, <i>--cannot</i>, <i>--hasnt</i>, which lets you check if features of an NBD server are <i>not</i> supported.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) adds support for <i>--uri</i> which just prints the canonical URI of the server.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) now prints human sizes for block size constraints (Eric Blake).</p> <h3>Language bindings</h3>
<p>New <b>libnbd-rust</b>(3) manual page added, providing an overview for writing Rust programs using libnbd.</p>
<p>Rust documentation has been improved by using a custom translator from our own documentation format (Perl POD) to rustdoc.</p>
<p>Some Rust compiler warnings were fixed (Eric Blake).</p>
<p>OCaml bindings now support zero-copy in AIO pread and pwrite functions. This change is backwards compatible with existing code. (Thanks Nicolas Ojeda Bar, Anil Madhavapeddy, Simon Cruanes).</p>
<p>OCaml bindings now use &quot;Gc.finalize&quot; (OCaml-level finalizers instead of C-level finalizers) which improves compatibility in OCaml 5.1.1 and above (Guillaume Munch-Maccagnoni).</p>
<p>OCaml ≥ 4.05 is formally required and checked in <i>./configure</i>. Previously we did not specify a minimum version of OCaml, but in practice versions older than 4.05 probably didn't work.</p> <h3>Tests</h3>
<p>Fuzzing approach was changed to use asynchronous commands. This improves speed of fuzzing greatly and should find more issues.</p>
<p>Multiple CI fixes (Eric Blake).</p>
<p>Respect the user's choice of qemu-nbd, nbdkit and other binaries from (eg) &quot;./configure NBDKIT=/some/nbdkit&quot;. Previously we would often test against binaries found on the path even if the user had specified other binaries to use.</p> <h3>Other improvements and bug fixes</h3>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) now gracefully disconnects from the server in error cases, improving output (Eric Blake).</p>
<p>&quot;struct nbd_handle&quot; now contains a magic value which is checked on entry to libnbd, which should identify mistakes where programs calling libnbd pass in an incorrect pointer.</p> <h3>Documentation</h3>
<p>An example was added of how to use userfaultfd to mmap an NBD-backed drive. See <i>examples/userfault-map.c</i> in the libnbd sources.</p>
<p>Documentation of acceptable handle states in the man pages has been improved.</p> <h3>Build</h3>
<p><i>contrib/libnbd.m4</i> is a contributed configure test for libnbd (Bruno Haible).</p>
<p>&quot;./configure --with-bash-completions&quot; will now fail if the required bash-completions package is not installed.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Eric Blake</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Thomas Weißschuh</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
