---
title: "guestfs-tools-release-notes-1.52(1)"
name: "guestfs-tools-release-notes-1-52"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-tools-release-notes-1-52/"
description: "guestfs-tools-release-notes – guestfs tools release Notes"
---

<p>guestfs-tools-release-notes – guestfs tools release Notes</p> <h2>RELEASE NOTES FOR GUESTFS TOOLS 1.52</h2>
<p>These are the release notes for guestfs tools stable release 1.52. This describes the major changes since 1.50.</p>
<p>Guestfs tools 1.52.0 was released on <b>5 January 2024</b>.</p> <h3>virt-dib was removed</h3>
<p>virt-dib, a tool that built disk images using diskimage-builder descriptions has been removed. It only supported an older version of the diskimage-builder metadata. See also: https://bugzilla.redhat.com/1910039</p> <h3>virt-builder</h3>
<p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) now prints better error messages when a specific URL cannot be downloaded.</p> <h3>virt-builder-repository</h3>
<p>Fix GPG repository signing (thanks Allard Berends).</p> <h3>virt-customize</h3>
<p>New <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) <i>--chown</i> and <i>--tar-in</i> options. (Also available in virt-builder and virt-sysprep.)</p> <h3>virt-diff</h3>
<p><b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1) no longer considers &quot;st_dev&quot; and &quot;st_ino&quot; fields, which means that guests where a file has moved across a mountpoint but is otherwise identical (size, path, etc) will not show up as a difference.</p> <h3>virt-drivers</h3>
<p><b>virt-drivers</b>(1) a tool which looks at the device drivers needed by a guest, can now look up vendor and device names using the PCI and USB IDs databases.</p> <h3>Common changes</h3>
<p>The common <i>--key</i> option now recognizes LVM names like <i>/dev/mapper/rhel_bootp--73--75--123-root</i> (Laszlo Ersek).</p>
<p>The <i>--key</i> option also supports a new <i>--key all:...</i> selector to try the same key on all devices.</p> <h3>Build changes</h3>
<p>Support for OCaml 5, and OCaml ≥ 4.07 is now the minimum (thanks Guillaume Munch-Maccagnoni, Jerry James, Josh Berdine, Jürgen Hötzel, Vincent Laviron).</p>
<p>Fix compatibility issues with libxml2 2.12.</p> <h3>Internals</h3>
<p>Fix an off-by-one error which caused very rare crashes in some of the virt tools.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://bugzilla.redhat.com/2175703</dt> 
<dd>virt-v2v failed to inspect RHEL9.2 guest due to kernel-core / kernel-modules-core subpackage split</dd> 
<dt>https://bugzilla.redhat.com/2168506</dt> 
<dd>RFE: Virt-v2v should recognize partition names like '/dev/mapper/rhel boot--73--75--123-root' in related keys option</dd> 
<dt>https://bugzilla.redhat.com/1910039</dt> 
<dd>virt-dib doesn't work with newer diskimage-builder version on RHEL8</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://libguestfs.org/</p> <h2>AUTHORS</h2>
<dl> 
<dt>Jürgen Hötzel</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Richard W.M. Jones</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
