---
title: "libnbd-release-notes-1.14(1)"
name: "libnbd-release-notes-1-14"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-14/"
description: "libnbd-release-notes-1.14 – release notes for libnbd 1.14"
---

<p>libnbd-release-notes-1.14 – release notes for libnbd 1.14</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.14. This describes the major changes since 1.12.</p>
<p>libnbd 1.14.0 was released on <b>1 August 2022</b>.</p> <h3>Security</h3>
<p>No security issues were found in this release.</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<p>No new APIs were added in this release.</p> <h3>Enhancements to existing APIs</h3>
<p>Optimizations to <b>nbd_pread_structured</b>(3) (Eric Blake).</p>
<p>Many performance enhancements in the Python bindings: &quot;nbd.pread&quot; now avoids an extra memory allocation and copy. Buffers can now be passed to &quot;nbd.Buffer.from_bytearray&quot;. New methods &quot;nbd.Buffer.{to,from}_buffer&quot; allow control over copying and sharing &quot;nbd.Buffer&quot;. Any buffer-like object can be used in &quot;nbd.aio_{pread,pwrite}&quot;. &quot;len(nbd.Buffer(n))&quot; now works. Improve error messages when the wrong types are passed to several APIs. Fix usage of &quot;PyGILState&quot;. (Eric Blake)</p>
<p>Golang &quot;AioBuffer&quot; now calls panic on invalid usage (Nir Soffer).</p>
<p>In golang tests, use &quot;GOTRACEBACK=crash&quot; so we get full core dumps on failures.</p>
<p>kTLS should now work (transparently) when available in the kernel and GnuTLS. Use of kTLS will be indicated in debug output. (Daiki Ueno, František Krenželok)</p> <h3>Tools</h3>
<p>New <b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1) tool which can efficiently hexdump the contents of an NBD server.</p>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) now obeys the NBD server minimum/preferred block size when copying, which should make it more efficient and avoids issues with some qemu-nbd configurations where the minimum block size must be obeyed for correct operation.</p> <h3>Tests</h3>
<p>New tests for &quot;nbd+vsock://&quot; URI support.</p> <h3>Other improvements and bug fixes</h3>
<p>Fixed rare TLS deadlock when reading from slow servers, and support for clean shutdown when connecting to qemu-nbd over TLS (thanks Michael Ablassmeier).</p>
<p>The library now uses the GnuTLS flag &quot;GNUTLS_NO_SIGNAL&quot; (if available) which ensures that TLS connections should not cause the main program to exit with &quot;SIGPIPE&quot; in certain cases of server failure. (Libnbd has long used &quot;MSG_NOSIGNAL&quot; on non-TLS connections which has a similar effect.)</p>
<p>Various enhancements to fuzzing were made, including support for AFL++ clang-LTO mode, ASAN, allowing seed test cases to be captured, and extended testing of APIs.</p>
<p>Tests were fixed so they should pass on RHEL 7 and FreeBSD.</p> <h3>Documentation</h3>
<p>No changes in this release.</p> <h3>Build</h3>
<p>&quot;ARRAY_SIZE&quot; macro added to simplify static array sizing (thanks Laszlo Ersek).</p>
<p>Various errors found by Coverity were fixed.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Eric Blake</dt> 
 
<dt>Nir Soffer</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
