---
title: "guestfs-tools-release-notes-1.48(1)"
name: "guestfs-tools-release-notes-1-48"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-tools-release-notes-1-48/"
description: "guestfs-tools-release-notes – guestfs tools release Notes"
---

<p>guestfs-tools-release-notes – guestfs tools release Notes</p> <h2>RELEASE NOTES FOR GUESTFS TOOLS 1.48</h2>
<p>These are the release notes for guestfs tools stable release 1.48. This describes the major changes since 1.46.</p>
<p>Guestfs tools 1.48.0 was released on <b>14 March 2022</b>.</p> <h3>virt-builder</h3>
<p>New templates: &quot;alma-8.5&quot;, &quot;centosstream-8&quot;, &quot;debian-11&quot;, &quot;fedora-34&quot;, &quot;fedora-34&quot; (armv7l), &quot;fedora-35&quot; &quot;fedora-35&quot; (aarch64) (Lars Kaiser, Stef Walter).</p>
<p>New fedora-34 (armv7l) template is built to use UEFI.</p> <h3>virt-customize</h3>
<p>The yescrypt password hashing method is now supported (Björn Esser).</p> <h3>virt-inspector</h3>
<p>Recognise &quot;kalilinux&quot;, &quot;kylin&quot; and &quot;msdos&quot; operating systems / Linux distros (Laszlo Ersek).</p>
<p>Inspection of LUKS encrypted filesystems placed directly on logical volumes is now supported, but you will need libguestfs ≥ 1.48 (Laszlo Ersek).</p> <h3>virt-sysprep</h3>
<p>Add a new default operation called &quot;net-nmconn&quot; which removes NetworkManager connection profiles (Laszlo Ersek).</p> <h3>virt-win-reg</h3>
<p>&quot;virt-win-reg --version&quot; now prints both the version of guestfs tools and the libguestfs library that it is linked with.</p> <h3>Common changes</h3>
<p>All OCaml tools now suppress line wrapping when output is redirected to a file (to make it easier to parse logs with external programs). There is a new <i>--wrap</i> option which can be used to re-enable line wrapping to files if needed (Laszlo Ersek).</p> <h3>Build changes</h3>
<p>Multiple fixes to make it easier to build against either the system installed libguestfs or a locally built libguestfs (Laszlo Ersek).</p>
<p>Fix multiple OCaml warnings. Remove some deprecated OCaml features. We now require OCaml ≥ 4.04.</p>
<p>Multiple fixes to valgrind support for glibc 2.35, OCaml 4.13 and libvirt 7.7. &quot;make check-valgrind&quot; should now work.</p> <h3>Internals</h3>
<p>New OCaml &quot;On_exit&quot; module (from libguestfs-common) is used instead of custom on-exit and signal handling.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://bugzilla.redhat.com/2003706</dt> 
<dd>virt-install armv7 guest on aarch64 host doesn't work, no LPAE support and no PCI devices</dd> 
<dt>https://bugzilla.redhat.com/1995391</dt> 
<dd>RFE: virt-inspector fails to detect the distro and applications on Kylin-Desktop-V10 image</dd> 
<dt>https://bugzilla.redhat.com/1980922</dt> 
<dd>virt-sysprep doesn't cleanup NetworkManager connection files</dd> 
<dt>https://bugzilla.redhat.com/1961160</dt> 
<dd>The version is incorrect when running 'virt-win-reg --version'</dd> 
<dt>https://bugzilla.redhat.com/1820221</dt> 
<dd>Log lines wrapping make log parsing difficult</dd> 
<dt>https://bugzilla.redhat.com/1658126</dt> 
<dd>Virt-v2v can't convert guest using LUKS-on-LV</dd> 
<dt>https://bugzilla.redhat.com/1633328</dt> 
<dd>Armv7 guest fails to boot with qemu-3.0.0-1</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://libguestfs.org/</p> <h2>AUTHORS</h2>
<dl> 
<dt>Björn Esser</dt> 
 
<dt>Lars Kaiser</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Stef Walter</dt> 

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
