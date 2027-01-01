---
title: "guestfs-tools-release-notes-1.54(1)"
name: "guestfs-tools-release-notes-1-54"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-tools-release-notes-1-54/"
description: "guestfs-tools-release-notes – guestfs tools release Notes"
---

<p>guestfs-tools-release-notes – guestfs tools release Notes</p> <h2>RELEASE NOTES FOR GUESTFS TOOLS 1.54</h2>
<p>These are the release notes for guestfs tools stable release 1.54. This describes the major changes since 1.52.</p>
<p>Guestfs tools 1.54.0 was released on <b>21st May 2025</b>.</p> <h3>New repository location</h3>
<p>The upstream git repository is now: https://github.com/libguestfs/guestfs-tools</p> <h3>virt-customize</h3>
<p>New <i>--inject-blnsvr</i> which can be used to inject the Windows memory balloon server into guests.</p>
<p><i>--inject-virtio-win</i> no longer supports the &quot;osinfo&quot; method (use libosinfo for virtio-win driver information), as it is no longer maintained and had got quite out of date. The default method using virtio-win directory names is more reliable and preferred in all instances (Cole Robinson).</p> <h3>virt-drivers</h3>
<p>Handle large output of the <b>rpm</b>(1) command when listing drivers in some SUSE guests.</p> <h3>virt-make-fs</h3>
<p>Use the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) <i>-S</i> option to disable seccomp protection when we also use the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) <i>-z</i> option, as the two options are incompatible and cause crashes on some Linux distros.</p> <h3>virt-resize</h3>
<p>Correct the calculation of the target disk. In some cases with the <i>--resize</i> option it was not calculated correctly and partition creation on the target would fail with a confusing error.</p>
<p>We now use stderr consistently for debug messages.</p> <h3>Common changes</h3>
<p>Add support for LoongArch (liuxiang from Loongson).</p>
<p>Fix OCaml bytecode builds (Jerry James, Ilya Leoshkevich).</p>
<p>Allow &quot;nbd+unix://&quot; URIs in <i>-a</i> parameters to several tools.</p>
<p>Add a git-publish profile (Kashyap Chamarthy).</p> <h3>Build changes</h3>
<p>json-c is now required. This replaces Jansson which was previously used for parsing JSON input files.</p>
<p>OCaml ≥ 4.08 is now required.</p>
<p>OCaml oUnit is no longer used.</p>
<p>We now assume that &quot;__attribute__((cleanup))&quot; always works. This requires gcc or Clang.</p>
<p>Add support for GCC 14 and 15.</p>
<p>Some deprecated autoconf macros are no longer used.</p>
<p>Fix some issues when building on macOS (Mohamed Akram).</p>
<p>Fix compatibility with GNU gettext 0.25.</p> <h3>Internals</h3>
<p>The tests were modified to use a set of common functions and remove use of the weird $TEST_FUNCTIONS macro, similar to how we do it in nbdkit.</p>
<p>Some internal OCaml List and String functions that we used have been replaced by ones from the OCaml stdlib, reducing code maintenance.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://issues.redhat.com/browse/RHEL-32099</dt> 
<dd>Harden grub2-mkconfig to avoid overwriting /boot/efi/EFI/redhat/grub.cfg</dd> 
<dt>https://issues.redhat.com/browse/RHEL-67560</dt> 
<dd>Improve the error info when virt-customize options are used for incompatible guest OS [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-67565</dt> 
<dd>Improve the error info when virt-customize options are used for incompatible guest OS [rhel-10.1]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-77989</dt> 
<dd>CentOS 9 Migration from VMWare to Openshift Virt fails [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-80214</dt> 
<dd>virt-drivers fails on opensuse guest if kernel-source is installed</dd> 
<dt>https://github.com/libguestfs/guestfs-tools/issues/16</dt> 
<dd>Issues building on macOS</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://libguestfs.org/</p> <h2>AUTHORS</h2>
<dl> 
<dt>Jerry James</dt> 
 
<dt>Kashyap Chamarthy</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>liuxiang</dt> 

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
