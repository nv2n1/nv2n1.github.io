---
title: "libnbd-security(3)"
name: "libnbd-security"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnbd-security/"
description: "libnbd-security – information about past security issues in libnbd"
---

<p>libnbd-security – information about past security issues in libnbd</p> <h2>DESCRIPTION</h2>
<p>This page details past security issues found in libnbd.</p>
<p>For how to report new security issues, see the &quot;SECURITY&quot; file in the top level source directory, also available online here: https://gitlab.com/nbdkit/libnbd/blob/master/SECURITY</p> <h3>CVE-2019-14842 protocol downgrade attack when using &quot;LIBNBD_TLS_REQUIRE&quot;</h3>
<p>See the full announcement and links to mitigation, tests and fixes here: https://www.redhat.com/archives/libguestfs/2019-September/msg00128.html</p> <h3>remote code execution vulnerability</h3>
<p>See the full announcement here: https://www.redhat.com/archives/libguestfs/2019-October/msg00060.html</p> <h3>CVE-2021-20286 denial of service when using <b>nbd_set_opt_mode</b>(3)</h3>
<p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2021-March/msg00092.html</p> <h3>CVE-2022-0485 silent data corruption when using <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1)</h3>
<p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2022-February/msg00104.html</p> <h3>integration testing denial of service with block status</h3>
<p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2023-July/032035.html</p> <h3>CVE-2023-5215 negative size result from <b>nbd_get_size</b>(3)</h3>
<p>See the full announcement here: https://listman.redhat.com/archives/libguestfs/2023-September/032711.html</p> <h3>CVE-2023-5871 assertion failure for 64-bit flags passed to <b>nbd_block_status</b>(3)</h3>
<p>See the full announcement here: https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/5CRC7LRTN35WPZZ4BT6NAMH4JGMF47IK/</p> <h3>CVE-2024-7383 multiple flaws in TLS server certificate checking</h3>
<p>See the full announcement here: https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/LHR3BW6RJ7K4BJBQIYV3GTZLSY27VZO2/</p> <h3>CVE-2025-14946 unsanitized hostnames in nbd+ssh URIs allow remote execution</h3>
<p>See the full announcement here: https://lists.libguestfs.org/archives/list/guestfs@lists.libguestfs.org/thread/YZMBF3SJRWTRVT5L3KWSNHITFTRMQNTT/</p> <h3>command injection in nbd+ssh URIs socket and nbd-port parameters</h3>
<p>See the following commit for details: https://gitlab.com/nbdkit/libnbd/-/commit/e50bbd2681117c2dd8bb9f2b3f3105c7a9182f5a</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
