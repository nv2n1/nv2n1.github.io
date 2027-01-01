---
title: "virt-v2v-release-notes-2.8(1)"
name: "virt-v2v-release-notes-2-8"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-release-notes-2-8/"
description: "virt-v2v-release-notes – virt-v2v release notes for 2.8"
---

<p>virt-v2v-release-notes – virt-v2v release notes for 2.8</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for <b>virt-v2v 2.8</b>. This describes the major changes since 2.6.</p>
<p>Virt-v2v 2.8.0 was released on <b>11th June 2025</b>.</p> <h3>New features</h3>
<p>New <b>virt-v2v-open</b>(1) tool. This can be used to open the virt-v2v source and run a user program on it. For example <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) or <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) can be used to examine the source to discover what operating systems or files are present before conversion.</p>
<p>Windows Server 2025 is supported (thanks Ming Xie).</p>
<p>Two features have been added to enhance data integrity. Firstly you can specify a &quot;&lt;checksum&gt;&quot; field for each input disk (when importing from libvirt). Virt-v2v will verify the checksum of the actual disk matches the expected checksum. Secondly virt-v2v in debug mode now computes the blkhash (a type of checksum) of the converted disk and prints it out, allowing you to compare the blkhash with the final output.</p>
<p>The UEFI secureboot property is now modelled correctly, and (for outputs which support it) is reflected in the output metadata (thanks Daniel Berrange, Andrea Bolognani, Ming Xie).</p>
<p>Parallel disk copies are now possible, using the <i>--parallel=N</i> option. The default behaviour is still to do serial copies.</p>
<p><b>virt-v2v-in-place</b>(1) has a new <i>-O</i> option. This generates the same output as <b>virt-v2v-inspector</b>(1), allowing callers to combine both passes into one.</p>
<p>Virtio-win driver selection has been made more robust. It now selects the correct drivers to install in more cases, and avoids installing unnecessary debugging and SRIOV files. Libosinfo is no longer used for this as the osinfo metadata used had grown out of date. (Cole Robinson)</p>
<p>We now check filesystem integrity (using tools like <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8)) before and after conversion, to ensure both that we fully understand the filesystem before conversion and that no corruption has happened during conversion. At the moment this is only implemented for Btrfs, ext4 and XFS.</p> <h3>Features removed</h3>
<p>Handling of <i>kmod-xenpv</i> has been removed. This only applied to RHEL 3 and RHEL 4 guests being converted from very ancient versions of Xen (Cole Robinson).</p>
<p>Some options that have been deprecated since 2018 and earlier were removed:</p>
<dl> 
<dt><i>--compressed</i></dt> 
<dd>Use <i>-oo compressed</i> instead.</dd> 
<dt><i>--no-trim</i></dt> 
<dd>This did nothing.</dd> 
<dt><i>--password-file</i></dt> 
<dd>Use <i>--ip</i> instead.</dd> 
<dt><i>--qemu-boot</i></dt> 
<dd>Use <i>-oo qemu-boot</i> instead.</dd> 
<dt><i>--vddk-*</i></dt> 
<dd>Use <i>--io vddk-*</i> instead.</dd> 
<dt><i>--vdsm-*</i></dt> 
<dd>Use <i>--oo vdsm-*</i> instead.</dd> 
<dt><i>--vmtype</i></dt> 
<dd>This did nothing.</dd>
</dl>
<p>The options <i>-o rhv-upload</i> and <i>-o rhv</i> have been renamed to <i>-o</i> <i>ovirt-upload</i> and <i>-o ovirt</i> respectively, although aliases for the other names remain.</p> <h3>Other fixes</h3>
<p>Update support page to cover RHEL 10 and Windows Server 2025.</p>
<p>When importing from libvirt sources, trim whitespace from around the &quot;&lt;name&gt;&quot; element, rather than creating a guest name containing that whitespace.</p>
<p>We no longer overwrite the EFI grub2 wrapper file (<i>/boot/efi/EFI/&lt;OS&gt;/grub.cfg</i>) on Fedora ≥ 34 and RHEL ≥ 9.0.</p>
<p>When removing packages during conversion, use yum, apt, and similar tools so that dependencies are also removed (Cole Robinson).</p>
<p>When some rpm commands run in the context of the guest produced more than 4MB of output, virt-v2v conversions would fail. This has now been fixed (thanks Nijin Ashok).</p>
<p>Virt-v2v is now compatible with guests that use dnf5.</p>
<p><i>-i vmx</i> mode now supports importing guests with SATA-emulated disks.</p>
<p>Converting from a VMware snapshot is now possible, when using VDDK, using the <i>io vddk-file=...</i> options (thanks Martin Necas).</p>
<p>Conversion failures when guest <i>/etc/resolv.conf</i> is immutable are common enough that we have now documented this problem in the manual (thanks Dan Clark).</p>
<p>Debug information now contains much more readable information about guest mountpoints, similar to the output of <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1).</p>
<p><i>-o libvirt</i> mode no longer generates its own osinfo short IDs. Instead we use the osinfo short IDs from libguestfs inspection (Cole Robinson).</p>
<p>Document how to activate Bitlocker for Windows 11 with vTPM (thanks Ming Xie).</p> <h3>Build changes</h3>
<p>json-c is now required. This replaces Jansson which was previously used for parsing JSON input files.</p>
<p>libguestfs ≥ 1.56 is now required.</p>
<p>OCaml ≥ 4.08 is now required.</p>
<p>libnbd ≥ 1.14 is now required.</p>
<p>nbdkit ≥ 1.28 is now required, although it is better to use more recent versions where possible.</p>
<p>OCaml oUnit is no longer used.</p>
<p>We now assume that &quot;__attribute__((cleanup))&quot; always works. This requires gcc or Clang.</p>
<p>The configure option <i>--with-virt-v2v-nbdkit-python-plugin</i> has been removed. It was only needed for very old versions of nbdkit and Python.</p>
<p>Tests should no longer break if ntfs-3g is not supported by libguestfs.</p>
<p>Fix compatibility with GNU gettext 0.25.</p> <h3>Internals</h3>
<p>The tests were modified to use a set of common functions and remove use of the weird $TEST_FUNCTIONS macro, similar to how we do it in nbdkit.</p>
<p>The way we generate the phony virtio-win drivers (for testing) has been simplified. Also there are new regression tests to ensure that virt-v2v installs the correct set of driver files. (Cole Robinson).</p>
<p>Phony Windows guests are now generated for several different versions of Windows, allowing more broad testing (Cole Robinson).</p>
<p>Some deprecated autoconf macros are no longer used.</p>
<p><b>nbdkit-cacheextents-filter</b>(1) is no longer used, as it did not help performance now that we have switched to using <b>nbdcopy</b>(1) (thanks Martin Kletzander).</p>
<p>With multi-disk guests, in some common cases we are now able to use a single <b>nbdkit</b>(1) instance to read or write all disks, instead of needing to run an nbdkit instance per disk, which can greatly reduce the number of external processes that virt-v2v will run. The performance and results should not be different. To take full advantage of this you have to use nbdkit ≥ 1.44.</p>
<p>Several typos and spelling mistakes in the documentation were fixed (thanks Eric Blake).</p>
<p>Duplicated code used to parse input (<i>-i</i>) and output (<i>-o</i>) options across the tools has been refactored in one place.</p>
<p>Some internal OCaml List and String functions that we used have been replaced by ones from the OCaml stdlib, reducing code maintenance.</p> <h3>Bugs fixed</h3>
<dl> 
<dt>https://issues.redhat.com/browse/MTV-2256</dt> 
<dd>Document issues with upgrading Windows guests after conversion</dd> 
<dt>https://issues.redhat.com/browse/RHEL-32099</dt> 
<dd>Harden grub2-mkconfig to avoid overwriting /boot/efi/EFI/redhat/grub.cfg</dd> 
<dt>https://issues.redhat.com/browse/RHEL-39077</dt> 
<dd>v2v can't convert the guest if info &quot;add_dracutmodules+=&quot; network-legacy &quot; is added to network-legacy.conf [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-58032</dt> 
<dd>v2v: add output file after virt-v2v-in-place conversion [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-65009</dt> 
<dd>Can't find drivers from virtio-win for win2025 guests during v2v conversion [rhel 10.0]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-65010</dt> 
<dd>Can't find drivers from virtio-win for win2025 guests during v2v conversion [rhel 9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-66197</dt> 
<dd>[MTV] migration failed with module &quot;network-legacy&quot; configured in RHEL 8 guests</dd> 
<dt>https://issues.redhat.com/browse/RHEL-67007</dt> 
<dd>[RFE] Add secureboot info in kubevirt output [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-67836</dt> 
<dd>RFE: Get the uefi.secureBoot.enabled setting from VMware sources [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-71522</dt> 
<dd>Migration Plan / vddk pod cannot remove open-vm-tools in case of dependencies [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-77989</dt> 
<dd>CentOS 9 Migration from VMWare to Openshift Virt fails [rhel-9.6]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-80080</dt> 
<dd>Converting a SUSE VM will fail if the kernel-source package is installed in the source VM</dd> 
<dt>https://issues.redhat.com/browse/RHEL-85508</dt> 
<dd>Improve checksumming and data consistency checks in virt-v2v, libnbd, nbdkit</dd> 
<dt>https://issues.redhat.com/browse/RHEL-85512</dt> 
<dd>Print blkhash of converted image in virt-v2v debugging output [9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-85514</dt> 
<dd>Print blkhash of converted image in virt-v2v debugging output [10.1]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-86022</dt> 
<dd>There is no nbdcopy info in v2v debug log since virt-v2v version 2.7.1-2 [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-88543</dt> 
<dd>virt-v2v-inspector is failing on snapshots of running VMs [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-88985</dt> 
<dd>Add possible roots to the virt-v2v-inspector output [rhel-9.7]</dd> 
<dt>https://issues.redhat.com/browse/RHEL-70840</dt> 
<dd>v2v can't convert win11-efi-secure guest with vtpm: &quot;Activation of partially decrypted BITLK device is not supported&quot; [rhel-9.6]</dd> 
<dt>https://github.com/libguestfs/virt-v2v/issues/79</dt> 
<dd>virt-v2v 2.7.4 error: libguestfs error: you must call guestfs_add_drive before guestfs_launch</dd> 
<dt>https://github.com/libguestfs/virt-v2v/issues/86</dt> 
<dd>Rename RHV to oVirt</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Authors of virt-v2v 2.8:</p>
<dl> 
<dt>Cole Robinson</dt> 
 
<dt>Krascovict Petrov</dt> 
 
<dt>Richard W.M. Jones</dt> 
 
<dt>Ricky Tigg</dt> 
 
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
