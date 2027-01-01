---
title: "virt-v2v-release-notes-2.4(1)"
name: "virt-v2v-release-notes-2-4"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-release-notes-2-4/"
description: "virt-v2v-release-notes – virt-v2v release notes for 2.4"
---

<p>virt-v2v-release-notes – virt-v2v release notes for 2.4</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for <b>virt-v2v 2.4</b>. This describes the major changes since 2.2.</p>
<p>Virt-v2v 2.4.0 was released on <b>5 January 2024</b>.</p> <h3>New features</h3>
<p>New <i>--block-driver</i> option which can be used to choose to install either virtio-blk or virtio-scsi drivers (Andrey Drobyshev).</p>
<p>The virt-v2v <i>--key</i> option now recognizes LVM names like <i>/dev/mapper/rhel_bootp--73--75--123-root</i> (Laszlo Ersek).</p>
<p>The <i>--key</i> option also supports a new <i>--key all:...</i> selector to try the same key on all devices.</p> <h3>Feature removed</h3>
<p>Support for RHEL 3 conversions has been removed.</p> <h3>Other fixes</h3>
<p>Conversions now set the &quot;host-model&quot; CPU in the output metadata, except where the source hypervisor overrides this. The exception is <i>-o qemu</i> mode which uses <i>-cpu host</i>. (Thanks Ming Xie, Laszlo Ersek, Dr. David Alan Gilbert, Daniel Berrangé)</p>
<p>virt-v2v will now look for bootloader configuration in <i>/boot/grub/grub.cfg</i> for UEFI guests (Andrey Drobyshev).</p>
<p>Invoke pnputil (if available) to install drivers, fixing some Windows conversions (Andrey Drobyshev).</p>
<p>Skip SELinux relabelling if the guest has disabled SELinux (Roman Kagan).</p>
<p>Several output modes now generate metadata to indicate whether the guest requires the RTC to be set to UTC (Linux) or localtime (most Windows). For example with <i>-o libvirt</i> this generates &lt;clock offset=&quot;utc|localtime&quot;/&gt;. (Thanks Lee Garrett, Laszlo Ersek)</p>
<p><i>-i ova</i> mode is now less strict about parsing the manifest file, which helps when converting some non-conforming OVA files.</p>
<p>Input modes using <i>-it ssh</i> now use the correct quoting (thanks Bill Sanders, Laszlo Ersek).</p>
<p><i>-i vmx</i> mode now rejects VMDK files explicitly, reducing a source of user confusion (thanks Ming Xie).</p>
<p>Multiple fixes to <i>-o kubevirt</i> mode. Also implement <i>-oo</i> <i>compressed</i> for this mode. (Thanks Xiaodai Wang, Ming Xie)</p>
<p><i>-o libvirt</i> mode now supports Rocky Linux (thanks Ming Xie).</p>
<p><i>-o openstack</i> documentation for cloud configurations fixed (thanks Ming Xie).</p>
<p><i>-o rhv-upload</i> mode has an improved error when the <i>-os</i> parameter is invalid or missing (thanks Junqin Zhou).</p> <h3>Build changes</h3>
<p>Support for OCaml 5, and OCaml ≥ 4.07 is now the minimum (thanks Guillaume Munch-Maccagnoni, Jerry James, Josh Berdine, Jürgen Hötzel, Vincent Laviron).</p>
<p>Fix several tests so they can handle the case where the operating system does not support btrfs or NTFS, instead of failing (Laszlo Ersek).</p>
<p>Fix compatibility issues with libxml2 2.12.</p> <h3>Internals</h3>
<p>Fix an off-by-one error which caused very rare crashes in virt-v2v.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://bugzilla.redhat.com/2182024</dt> 
<dd>improve UX when running as root and we can't chown v2v tmpdir or socks</dd> 
<dt>https://bugzilla.redhat.com/2175703</dt> 
<dd>virt-v2v failed to inspect RHEL9.2 guest due to kernel-core / kernel-modules-core subpackage split</dd> 
<dt>https://bugzilla.redhat.com/2172075</dt> 
<dd>Modify virt-v2v-output-openstack man page to add cloud.yaml related information</dd> 
<dt>https://bugzilla.redhat.com/2168506</dt> 
<dd>RFE: Virt-v2v should recognize partition names like '/dev/mapper/rhel boot--73--75--123-root' in related keys option</dd> 
<dt>https://bugzilla.redhat.com/2168082</dt> 
<dd>win11/2022 failed to start into OS after converting to local libvirt via virt-v2v on AMD EPYC-Milan CPU model host</dd> 
<dt>https://bugzilla.redhat.com/2166619</dt> 
<dd>kernel panic when booting into OS with rocky9 guest converted by v2v to local libvirt</dd> 
<dt>https://bugzilla.redhat.com/2166618</dt> 
<dd>There is virt-v2v: warning: unknown guest operating system: linux rocky 9.1 x86_64 when convert rocky guests to local libvirt</dd> 
<dt>https://bugzilla.redhat.com/2162444</dt> 
<dd>Enable '--oo compressed' for -o kubevirt</dd> 
<dt>https://bugzilla.redhat.com/2162332</dt> 
<dd>-o kubevirt mode must rename guest to comply with KubeVirt requirements: metadata.name: Invalid value: &quot;esx8.0-rhel8.8-x86_64&quot;: a lowercase RFC 1123 subdomain must consist of lower case alphanumeric characters, '-' or '.', and must start and end with an a</dd> 
<dt>https://bugzilla.redhat.com/1986386</dt> 
<dd>Improve error message when converting to rhv using the wrong data domain name which has a specific character</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of virt-v2v 2.4:</p>
<dl> 
<dt>Andrey Drobyshev</dt> 
 
<dt>Emilio Herrera</dt> 
 
<dt>grimst</dt> 
 
<dt>HATAYAMA Daisuke</dt> 
 
<dt>Jan Kuparinen</dt> 
 
<dt>Jürgen Hötzel</dt> 
 
<dt>Laszlo Ersek</dt> 
 
<dt>Pavel Borecki</dt> 
 
<dt>Piotr Drąg</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Roman Kagan</dt> 
 
<dt>Temuri Doghonadze</dt> 
 
<dt>Yuri Chornoivan</dt> 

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
