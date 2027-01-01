---
title: "libnbd-release-notes-1.22(1)"
name: "libnbd-release-notes-1-22"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libnbd-release-notes-1-22/"
description: "libnbd-release-notes-1.22 – release notes for libnbd 1.22"
---

<p>libnbd-release-notes-1.22 – release notes for libnbd 1.22</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for libnbd stable release 1.22. This describes the major changes since 1.20.</p>
<p>libnbd 1.22.0 was released on <b>11 February 2025</b>.</p> <h3>Security</h3>
<p>Multiple flaws in TLS server certificate checking were found and fixed (CVE-2024-7383). See https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/LHR3BW6RJ7K4BJBQIYV3GTZLSY27VZO2/ (thanks Jon Szymaniak, Daniel P. Berrangé).</p>
<p>If you find a security issue, please read <i>SECURITY</i> in the source (online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY). To find out about previous security issues in libnbd, see <b>libnbd-security</b>(3).</p> <h3>New APIs</h3>
<p><b>nbd_set_tls_hostname</b>(3) and <b>nbd_get_tls_hostname</b>(3) can be used to set and get the hostname used for TLS server certificate checking. This hostname, if set, is used in preference to the hostname of the server. This can be used when NBD connections are proxied, or transported over a Unix domain socket.</p>
<p><b>nbd_is_uri</b>(3) applies a heuristic to detect if something is likely to be an NBD URI or not.</p>
<p><b>nbd_get_subprocess_pid</b>(3) returns the process ID (PID) of the subprocess created by functions such as <b>nbd_connect_command</b>(3).</p> <h3>Enhancements to existing APIs</h3>
<p>As an extension to <b>nbd_connect_uri</b>(3), you can now connect to &quot;nbd+ssh://&quot; or &quot;nbds+ssh://&quot; URIs, creating an NBD tunnel over an SSH connection. This is very convenient when you have SSH access to a remote host, but a firewall prevents direct access to NBD ports.</p> <h3>Protocol</h3>
<p>We now print the full error message string if one is sent by the server. nbdkit ≥ 1.42 will send full error messages from plugins over the NBD connection to compatible NBD clients like libnbd 1.22 or qemu.</p> <h3>Tools</h3>
<p>Fix <b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1) so that TLS URIs using &quot;?tls-certificates&quot; or &quot;?tls-psk-file&quot; now work properly (Jon Szymaniak).</p>
<p><b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1) has a new <i>--offset</i> option (Eric Blake).</p> <h3>Language bindings</h3>
<p>Various fixes to the Rust bindings (thanks Hanna Czenczek).</p>
<p>The documentation included in the Rust bindings has been improved greatly.</p> <h3>Other improvements and bug fixes</h3>
<p>Common code is now used to get the size of block devices, and this has been fixed to work properly on BSD. This affected at least nbdcopy when used to copy to and from block devices on BSD.</p> <h3>Documentation</h3>
<p>Fix links to <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a></b>(1) and other pages in HTML-generated documentation (Vera Wu).</p>
<p>In <b>nbd_connect_uri</b>(3) we documented small differences in the way that we parse NBD URIs versus qemu.</p>
<p><b>nbd_connect_uri</b>(3) adds additional documentation on the reserved VSock port numbers.</p> <h3>Build</h3>
<p>gnutls ≥ 3.5.18 is now required. This matches the version needed by qemu. If using RHEL, this means that RHEL ≥ 8 is now required.</p>
<p>libnbd should now compile on macOS.</p>
<p><i>examples/connect-benchmark</i> is a new example that can be used to benchmark connections.</p>
<p>Add support for GCC 15.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<dl> 
<dt>Daniel P. Berrangé</dt> 
 
<dt>Eric Blake</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Jon Szymaniak</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
