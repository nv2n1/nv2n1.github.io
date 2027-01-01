---
title: "virt-drivers(1)"
name: "virt-drivers"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-drivers/"
description: "virt-drivers – Detect bootloader, kernel and drivers inside guest"
---

<p>virt-drivers – Detect bootloader, kernel and drivers inside guest</p> <h2>SYNOPSIS</h2>
<pre><code> virt-drivers [--options] -d domname
 virt-drivers [--options] -a disk.img</code></pre><h2>DESCRIPTION</h2>
<p>This tool can detect the bootloader, kernel and drivers inside some guests from only the disk image. It can detect, for example, whether a disk image needs BIOS or UEFI to boot, and whether it supports virtio or requires slower emulated devices.</p> <h3>Notes</h3>
<p>Normally you should distribute hypervisor metadata (eg. libvirt XML or OVF) alongside disk images to tell the hypervisor how to boot them. This tool is used when this metadata has not been provided. Work with the supplier of the disk image to get them to provide proper metadata.</p> <h2>XML FORMAT</h2>
<p>The output is an XML document. At the top level it lists the operating systems found (the same as <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1)):</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     &lt;root&gt;/dev/sda2&lt;/root&gt;
     &lt;name&gt;linux&lt;/name&gt;
     &lt;arch&gt;x86_64&lt;/arch&gt;
     &lt;distro&gt;fedora&lt;/distro&gt;
     ...
   &lt;/operatingsystem&gt;
   &lt;operatingsystem&gt;
     &lt;root&gt;/dev/sdb1&lt;/root&gt;
     ...
   &lt;/operatingsystem&gt;
 &lt;/operatingsystems&gt;
</pre> <h3>&lt;firmware&gt;</h3>
<p>The &lt;firmware&gt; element lists the firmware which is required to boot the guest. For UEFI it will additionally show the EFI system partition (&quot;ESP&quot;). Guests may support multiple boot firmwares. For example this guest is detected as using UEFI boot, and the UEFI ESP is the first partition of the first disk:</p>

<pre> &lt;operatingsystems&gt;
   &lt;firmware type='uefi'&gt;/dev/sda1&lt;/firmware&gt;
   &lt;operatingsystem&gt;
     ...
</pre> <h3>&lt;bootloader&gt; and &lt;kernel&gt;</h3>
<p>The &lt;bootloader&gt; element shows the bootloader found in the Linux guest. If known, this may contain information about what Linux kernels are provided. For example:</p>

<pre> &lt;operatingsystems&gt;
   &lt;firmware type='bios'/&gt;
   &lt;operatingsystem&gt;
     &lt;root&gt;/dev/sda2&lt;/root&gt;
     &lt;name&gt;linux&lt;/name&gt;
     ...
     &lt;bootloader type='grub2' config='/boot/grub2/grub.cfg'&gt;
       &lt;kernel&gt;
         &lt;name&gt;kernel&lt;/name&gt;
         &lt;version&gt;6.1.0-0.rc6.46.fc38.x86_64&lt;/version&gt;
         &lt;vmlinuz&gt;/boot/vmlinuz-6.1.0-0.rc6.46.fc38.x86_64&lt;/vmlinuz&gt;
         &lt;modules&gt;
           ...
         &lt;/modules&gt;
         &lt;supports_virtio_blk/&gt;
         &lt;supports_virtio_net/&gt;
         ...
       &lt;/kernel&gt;
     &lt;/bootloader&gt;
</pre>
<p>Many more fields are usually available for Linux guests, including a complete list of kernel modules and information about support for virtio. For a complete example see: https://github.com/libguestfs/guestfs-tools/tree/master/drivers</p> <h3>&lt;drivers&gt;</h3>
<p>The &lt;drivers&gt; element lists information about drivers found in Windows guests:</p>

<pre> &lt;operatingsystems&gt;
   &lt;firmware type='bios'/&gt;
   &lt;operatingsystem&gt;
     &lt;root&gt;/dev/sda2&lt;/root&gt;
     &lt;name&gt;windows&lt;/name&gt;
     ...
     &lt;drivers&gt;
       &lt;driver&gt;
         &lt;name&gt;scsidev&lt;/name&gt;
         &lt;pci vendor='1077' device='1216' subsystem='8471101E'/&gt;
         &lt;pci vendor='1077' device='1216' subsystem='8493101E'/&gt;
       &lt;/driver&gt;
       ...
     &lt;/drivers&gt;
</pre>
<p>The driver name (eg. &quot;scsidev&quot;) corresponds to the Windows driver <i>.INF</i> file (eg. <i>scsidev.inf</i>). The list of PCI, USB etc devices are the matching devices which would cause this driver to load at boot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. The URI format is compatible with guestfish. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--blocksize</b> <b>512</b></dt> 
 
<dt><b>--blocksize</b> <b>4096</b></dt> 
<dd>This parameter sets the sector size of the disk image added with <i>-a</i> option and is ignored for libvirt guest added with <i>-d</i> option. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-get-kernel normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format</b> raw|qcow2|..</dt> 
 
<dt><b>--format</b> auto</dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for the <i>-a</i> option on the command line. <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>--key</b> SELECTOR</dt> 
<dd>Specify a key for LUKS, to automatically open a LUKS device when using the inspection.</dd>
</dl> <dl> 
<dt><b>--key</b> NAME<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> UUID<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> <b>all:key:</b>KEY_STRING</dt> 
<dd>&quot;NAME&quot; is the libguestfs device name (eg. &quot;/dev/sda1&quot;). &quot;UUID&quot; is the device UUID. &quot;all&quot; means try the key against any encrypted device. <p>Use the specified &quot;KEY_STRING&quot; as passphrase.</p> </dd> 
<dt><b>--key</b> NAME<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> UUID<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> <b>all:file:</b>FILENAME</dt> 
<dd>Read the passphrase from <i>FILENAME</i>.</dd> 
<dt><b>--key</b> NAME<b>:clevis</b></dt> 
 
<dt><b>--key</b> UUID<b>:clevis</b></dt> 
 
<dt><b>--key</b> <b>all:clevis</b></dt> 
<dd>Attempt passphrase-less unlocking for the device with Clevis, over the network. Please refer to &quot;ENCRYPTED DISKS&quot; in <b>guestfs</b>(3) for more information on network-bound disk encryption (NBDE). <p>Note that if any such option is present on the command line, QEMU user networking will be automatically enabled for the libguestfs appliance.</p> </dd>
</dl> 
<dl> 
<dt><b>--keys-from-stdin</b></dt> 
<dd>Read key or passphrase parameters from stdin. The default is to try to read passphrases from the user by opening <i>/dev/tty</i>. <p>If there are multiple encrypted devices then you may need to supply multiple keys on stdin, one per line.</p> </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t print ordinary progress messages.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Wrap error, warning, and informative messages. This is the default when the output is a tty. If the output of the program is redirected to a file, wrapping is disabled unless you use this option.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>For other environment variables which affect all libguestfs programs, see &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3).</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), <b><a href="/docs/linux/man/1-virt-get-kernel/">virt-get-kernel</a></b>(1), <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
