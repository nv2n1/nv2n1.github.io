---
title: "libnbd-release-notes-1.10(1)"
name: "libnbd-release-notes-1-10"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-10/"
description: "libnbd-release-notes-1.10 – release notes for libnbd 1.10"
---

<p>libnbd-release-notes-1.10 – release notes for libnbd 1.10</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.10. This describes the major changes since 1.8.</p>
<p>libnbd 1.10.0 was released on <b>23 September 2021</b>.</p> <h3>Security</h3>
<p>There were no security bugs found in libnbd during this release cycle.</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<p>No new APIs were added in 1.10.</p> <h3>Enhancements to existing APIs</h3>
<p><b>nbd_get_uri</b>(3) no longer returns service names (eg. &quot;nbd://localhost:nbd&quot;). Instead it always returns raw port numbers for portability.</p>
<p><b>nbd_connect_uri</b>(3) now supports &quot;tls-certificates=<i>DIR</i>&quot; query parameter, making it much easier to connect to servers using TLS with X.509 certificates. Also error messages from this API have been improved in the case of some common URI user errors.</p>
<p>Python &quot;nbd.aio_connect&quot; implements support for &quot;AF_UNIX&quot; sockets.</p>
<p>Fix invalid use of &quot;unsafe.Pointer&quot; in Go bindings.</p> <h3>Tools</h3>
<p><b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) now uses a default request size of 256K (instead of 32M). This default performs better in most cases.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) has a new <i>--map --totals</i> mode which displays a summary of the map. Also new <i>--can</i> and <i>--is</i> options let you test export properties (eg. <i>--is read-only</i>).</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) <i>--map</i> option uses &quot;data&quot; instead of &quot;allocated&quot; because of ambiguity about what &quot;allocated&quot; means (Eric Blake, Nir Soffer).</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) shows the export size in both bytes and human units (like &quot;1K&quot;). The machine-parsable JSON output has not changed.</p>
<p><b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1) now supports efficient zeroing. Note this requires Linux kernel ≥ 5.14.</p>
<p><b>nbdsh</b>(1) has new option <i>-n</i> which avoids creating the implicit handle &quot;h&quot;. Also new option <i>-v</i> which enables debugging. Also the initial help banner is now context sensitive giving more relevant information depending on how nbdsh was invoked.</p> <h3>Tests</h3>
<p>CI tests were greatly enhanced and many platform-specific fixes were made. To view the latest CI tests and results see: https://gitlab.com/nbdkit/libnbd/-/pipelines (Martin Kletzander).</p>
<p>Tests now use the new &quot;GLIBC_TUNABLES&quot; feature, replacing &quot;MALLOC_CHECK_&quot; on glibc ≥ 2.34 (thanks Eric Blake, Siddhesh Poyarekar).</p> <h3>Other improvements and bug fixes</h3>
<p>The <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) progress bar should be displayed more accurately in multithreaded mode.</p> <h3>Documentation</h3>
<p>&quot;nbd_connect*&quot; and &quot;nbd_aio_connect*&quot; documentation has been revised and improved.</p>
<p>More consistent option styling is used throughout the documentation.</p>
<p><i>podwrapper.pl</i> has been unified (almost) with the copy in nbdkit.</p> <h3>Build</h3>
<p><i>configure.ac</i> now uses spaces consistently, and has been modernized to support the latest autotools (Eric Blake).</p>
<p>We now warn about large stack frames, and a few places which used large stack frames have been fixed.</p>
<p>Continue fuzzing using AFL++. Updated the fuzzing documentation.</p>
<p>Fix building from git with <i>--disable-ocaml</i>. As long as only &quot;ocamlc&quot; is installed, the generator should still be built and run (Martin Kletzander).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Anson Lo</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Martin Kletzander</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
