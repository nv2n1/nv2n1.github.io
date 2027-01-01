---
title: "virt-v2v-release-notes-2.10(1)"
name: "virt-v2v-release-notes-2-10"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-release-notes-2-10/"
description: "virt-v2v-release-notes – virt-v2v release notes for 2.10"
---

<p>virt-v2v-release-notes – virt-v2v release notes for 2.10</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for <b>virt-v2v 2.10</b>. This describes the major changes since 2.8.</p>
<p>Virt-v2v 2.10.0 was released on <b>6th January 2026</b>.</p> <h3>New features</h3>
<p>In <i>-o kubevirt</i> output mode, new <i>-oo disk</i> and <i>-oo create</i> options let you respectively override the output disk names, and avoid disk creation, letting you pre-create disks before running virt-v2v.</p>
<p>For VDDK sources:</p>
<ul> <li>A new <i>-io vddk-compression</i> option lets you enable compression for data read over the network.</li> <li><i>-io vddk-thumbprint</i> is now optional. If omitted, virt-v2v will automatically work it out from the VMware server.</li>
</ul>
<p>New <i>--memsize</i> and <i>--smp</i> options which let you override the default amount of memory and number of vCPUs assigned to the appliance. For certain complex guests it is occasionally necessary to adjust these, although usually virt-v2v should do the right thing automatically.</p>
<p><b>virt-v2v-inspector</b>(1) now detects Windows Antivirus and Group policy, and if found adds &quot;&lt;windows_antivirus/&gt;&quot; and &quot;&lt;windows_group_policy/&gt;&quot; elements respectively.</p> <h3>Features removed</h3>
<p>The following virt-v2v options have been removed:</p>
<dl> 
<dt><i>-io vddk-noextents</i></dt> 
<dd>This was an undocumented troubleshooting option. Any uses of it can simply be removed.</dd> 
<dt><i>--sm*</i> options</dt> 
<dd>The Red Hat Subscription Manager customization options did not work and have been removed (Cole Robinson).</dd>
</dl> <h3>Other fixes</h3>
<p>When checking ext4 filesystems before conversion, replay the dirty log to avoid e2fsck failing (thanks Ming Xie).</p>
<p>When checking XFS filesystems before and after conversion, cap the amount of memory used by the <b><a href="/docs/linux/man/8-xfs_repair/">xfs_repair</a></b>(8) utility (thanks Ming Xie, Eric Sandeen).</p>
<p>For output modes that write to local disk, in debugging output we now report the amount of space on the local (host) disk, in order to make it easier to debug certain out of space problems (thanks Martin Necas, Alex Kalenyuk).</p>
<p>Use <b>nbdkit-count-filter</b>(1) (if installed). In debugging mode this will print a summary of the number of bytes read, written, trimmed and zeroed when copying the guest, which can be useful when you want to know how much data was sent over the wire by virt-v2v.</p>
<p>For Windows virtio driver installation:</p>
<ul> <li>Fix this when there is a pending Windows Update (Vadim Rozenfeld).</li> <li>Fix this when Windows changes the timezone during firstboot (Vadim Rozenfeld).</li> <li>Skip driver installation when a newer/better virtio driver is already installed (Vadim Rozenfeld).</li> <li>Slightly modify how we patch the regsitry so that we don't break both Windows Update and &quot;pnputil /e&quot; driver enumeration.</li>
</ul>
<p>Display the versions of libnbd and nbdcopy in debugging output.</p>
<p>Fix SELinux relabelling for guests which use a separate <i>/usr</i> partition (thanks Germano Veit Michel, Ming Xie).</p>
<p>We now attempt to generate correct boot order for Linux BIOS guests. This is necessary with current SeaBIOS so that it initializes the correct boot disk, allowing the guest to boot if the bootloader is not on the first disk.</p>
<p>Name nbdkit subprocesses using the new <i>--name</i> option in nbdkit ≥ 1.46. This allows debugging and error messages from different nbdkit instances to be distinguished in log files.</p>
<p>A virtual floppy disk is no longer added to the output guest if qemu does not support it, even if the input guest has a floppy disk (Cole Robinson).</p>
<p>During conversion of Windows guests, if we have to create <i>C:\Program Files\Guestfs</i>, it is now created read-only for non-Administrator accounts (Cole Robinson).</p>
<p>For RHEL 7.2 conversions, ignore archived LVM VG configuration files, which previously caused a crash in Augeas during conversion (thanks Sean Haselden, Alasdair Kergon).</p>
<p>Handle .vmdk files in subdirectories on the ESXi server (thanks Ming Xie).</p>
<p>Fix UEFI conversions of Windows guests if <i>C:\Windows\Temp</i> exists but has a different upper/lowercase from the directory that Windows normally creates.</p> <h3>Documentation</h3>
<p>Refactored and improved documentation (thanks Ming Xie).</p>
<p>Link from <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) directly to official VMware documentation for removing VMware Tools.</p> <h3>Build changes</h3>
<p>libguestfs ≥ 1.58 is required.</p>
<p>nbdkit ≥ 1.46 is required.</p>
<p>Update &quot;make check-slow&quot; (&quot;slow tests&quot;) so we test more recent guest types.</p>
<p>We now test Windows UEFI conversions in the test suite.</p>
<p>&quot;./configure&quot; output has been colourized.</p>
<p>New configure <i>--disable-block-driver</i>, <i>--disable-glance</i>, <i>--disable-ovirt</i> and <i>--disable-xen</i> options allowing you to disable those features at compile time.</p>
<p>Basic github CI has been implemented. Pull requests now do the equivalent of &quot;./configure --enable-werror &amp;&amp; make &amp;&amp; make check&quot; on a few common platforms.</p> <h3>Internals</h3>
<p>The internal podwrapper tool used to process the documentation now has a new <i>--pp</i> to allow a preprocessor to be used. In particular we now use <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1) to preprocess some documentation.</p>
<p>In <i>Makefile.am</i>, &quot;$(NULL)&quot; can be used as a list terminator. This improves patch application.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://issues.redhat.com/browse/RHEL-100682</dt> 
<dd>Installing drivers on firstboot sometimes fail with PnP service not available [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-101599</dt> 
<dd>RFE: Allow -o kubevirt disks to be specified</dd> 
<dt>https://issues.redhat.com/browse/RHEL-102734</dt> 
<dd>virt-v2v can't convert guest with multiple disks from VMware since nbdkit-1.44.0-1</dd> 
<dt>https://issues.redhat.com/browse/RHEL-104352</dt> 
<dd>Change permission of guestfs folder created</dd> 
<dt>https://issues.redhat.com/browse/RHEL-108174</dt> 
<dd>selinux-relabel doesn't work across filesystem boundaries (because setfiles doesn't) [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-108991</dt> 
<dd>RFE: Set boot order for Linux BIOS guests based on grub location [rhel-10.1]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-110742</dt> 
<dd>RFE: Set boot order for guests in -o kubevirt output mode [rhel-10.1]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-113820</dt> 
<dd>guestfs crashed when running aug-init during a conversion</dd> 
<dt>https://issues.redhat.com/browse/RHEL-121728</dt> 
<dd>v2v can't convert guest with multiple windows OS on rhel10</dd> 
<dt>https://issues.redhat.com/browse/RHEL-124569</dt> 
<dd>Windows migration failed: mkdtemp: /Windows/Temp/ESP_XXXXXX: No such file or directory [rhel-10.2]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-125116</dt> 
<dd>setfiles runs out of memory in glibc fts_read [rhel-10.2 doc fix]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-125956</dt> 
<dd>virt-inspector detect if AV/GPOs are present in a VM [virt-v2v]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-90175</dt> 
<dd>Should remove floppy device for the guest after v2v conversion [rhel-10.2]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-97600</dt> 
<dd>Virt-v2v fails to convert some guests with libguestfs error: e2fsck</dd> 
<dt>https://issues.redhat.com/browse/RHEL-99313</dt> 
<dd>Improve the error info when converting a guest with less than 100 inodes by virt-v2v</dd> 
<dt>https://issues.redhat.com/browse/RHEL-99745</dt> 
<dd>Improve info about guest must not be running or must be shut down in virt-v2v related man page [rhel-10.1]</dd> 
<dt>https://github.com/libguestfs/virt-v2v/issues/100</dt> 
<dd>Please implement nbdkit-vddk-plugin's compression parameter in virt-v2v</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of virt-v2v 2.10:</p>
<dl> 
<dt>Alan Alberghini</dt> 
 
<dt>Cole Robinson</dt> 
 
<dt>Fco. Javier F. Serrador</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Ricky Tigg</dt> 
 
<dt>Vadim Rozenfeld</dt> 
 
<dt>Yuri Chornoivan</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2026 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
