---
title: "libnbd-release-notes-1.8(1)"
name: "libnbd-release-notes-1-8"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-8/"
description: "libnbd-release-notes-1.8 – release notes for libnbd 1.8"
---

<p>libnbd-release-notes-1.8 – release notes for libnbd 1.8</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.8. This describes the major changes since 1.6.</p>
<p>libnbd 1.8.0 was released on <b>7 June 2021</b>.</p>
<p>libnbd is now hosted on gitlab: https://listman.redhat.com/archives/libguestfs/2021-February/msg00021.html</p> <h3>Security</h3>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p>
<p>There was one security bug found in libnbd during this release cycle.</p>
<p><i>CVE-2021-20286 denial of service when using </i><b><i>nbd_set_opt_mode</i></b><i>(3)</i></p>
<p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2021-March/msg00092.html (Found and fixed by Eric Blake).</p> <h3>New APIs</h3>
<dl> 
<dt><b>nbd_get_private_data</b>(3)</dt> 
 
<dt><b>nbd_set_private_data</b>(3)</dt> 
<dd>These calls allow you to store either an unsigned integer or a pointer in the handle for the application to use for its own purposes.</dd> 
<dt><b>nbd_get_uri</b>(3)</dt> 
<dd>This call constructs an NBD URI which can be used to connect back to the same server (using <b>nbd_connect_uri</b>(3) or from other tools that support the NBD URI standard).</dd>
</dl> <h3>Enhancements to existing APIs</h3>
<p>Numeric IPv6 URIs (like &quot;nbd://[::1]/&quot;) are now supported.</p>
<p>libnbd gives a better error message if the server backlog overflows (thanks Xin Long, Lukas Doktor, Eric Blake, Martin Kletzander).</p> <h3>New features</h3>
<p>Continuous integration (CI) tests now run on every commit and merge request to the upstream repository (Martin Kletzander).</p> <h3>Tools</h3>
<p>A great deal of work has been done to improve the performance of <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1) (Nir Soffer, Eric Blake).</p>
<p>On Linux, nbdcopy now uses readahead when reading from files, and takes steps to preserve the host page cache.</p>
<p>nbdcopy new <i>--request-size</i> option to allow controlling the size of requests made to NBD servers. Adjusting this can affect performance (Nir Soffer).</p>
<p>nbdcopy now supports &quot;null:&quot; pseudo-target, where it discards the output. This is useful for benchmarking.</p>
<p>nbdcopy new <i>-v</i> flag to enable libnbd and other debugging.</p>
<p><b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1) <i>--list</i> (which lists all exports of a server) no longer exits early if one of the exports is inaccessible or there is a recoverable error (Eric Blake).</p>
<p>nbdinfo now prints the URI of each export in the output making it easier to connect back to each export.</p>
<p><b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1) is now multithreaded and supports issuing parallel NBD commands on a single connection as well as multi-conn, and other enhancements have been made. This resulted in around 50% performance improvement when tested with fio.</p>
<p>nbdfuse now supports nbdcopy-style &quot;[ CMD ]&quot;, eg: <br/> nbdfuse dir/ramdisk [ nbdkit memory 1G ]</p>
<p>nbdfuse now supports trimming. Also it supports fast zeroing, but this requires a forthcoming kernel patch before it will work.</p>
<p>nbdfuse sets the virtual file permissions appropriately if the NBD export is read-only.</p>
<p>nbdfuse new <i>-v</i> flag to enable libnbd and other debugging.</p> <h3>Tests</h3>
<p>Added a test of interoperability with <b><a href="/docs/linux/man/1-qemu-storage-daemon/">qemu-storage-daemon</a></b>(1). Note that qemu-storage-daemon was broken in qemu 6.0.0 so this test can fail unless you update to a fixed version (thanks Stefan Hajnoczi, Daniel Berrangé).</p>
<p>Added a test of nbdcopy with TLS which was previously untested.</p>
<p>Python code style tests are now opt-in using <br/> ./configure --enable-python-code-style</p>
<p>More tests should now run on FreeBSD and not be skipped.</p>
<p>nbdfuse tests now ensure that errors from NBD are transmitted through FUSE back to the local client.</p>
<p>&quot;MALLOC_CHECK_&quot; and &quot;MALLOC_PERTURB_&quot; are only enabled when running the tests, not when running libnbd programs from the build directory. This makes it easier to do benchmarks.</p> <h3>Other improvements and bug fixes</h3>
<p>The minimum C compiler is now ISO C99 (previously ANSI C90).</p>
<p>FUSE 3 (instead of FUSE 2) is now required to build nbdfuse.</p>
<p>The library tries harder not to leak thread-local storage memory on dlclose or exit. (Because of the design of Linux it is not always possible to avoid this, especially in multithreaded programs.)</p>
<p>Fix the progress bar in <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1).</p>
<p>UTF-8 export names are now processed and displayed properly by <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1).</p>
<p>The <i>--help</i> output of nbdcopy, nbdfuse and nbdinfo now displays a brief summary of all options and has some examples.</p>
<p>The generator now only requires ocamlc, not ocamlfind (Abhay Raj Singh).</p>
<p>Golang bindings now use and require golang modules.</p> <h3>Documentation</h3>
<p>Document using libnbd with the Meson build system.</p>
<p>Added Python examples.</p>
<p>Add example of how to integrate libnbd with libev (Nir Soffer).</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Martin Kletzander</p>
<p>Nir Soffer</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
