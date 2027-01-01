---

title: "virt-get-kernel(1)"
name: "virt-get-kernel"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-get-kernel/"
description: "virt-get-kernel – Extract kernel and ramdisk from guests"
---

<p>virt-get-kernel – Extract kernel and ramdisk from guests</p> <h2>SYNOPSIS</h2>
<pre><code> virt-get-kernel [--options] -d domname
 virt-get-kernel [--options] -a disk.img</code></pre><h2>DESCRIPTION</h2>
<p>This program extracts the kernel and initramfs from a guest.</p>
<p>The format of the disk image is automatically detected unless you specify it by using the <i>--format</i> option.</p>
<p>In the case where the guest contains multiple kernels, the one with the highest version number is chosen. To extract arbitrary kernels from the disk image, see <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1). To extract the entire &quot;/boot&quot; directory of a guest, see <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1).</p> <h2>OPTIONS</h2>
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
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
<dd>This option is used to make the output more machine friendly when being parsed by other programs. See &quot;MACHINE READABLE OUTPUT&quot; below.</dd> 
<dt><b>-o</b> directory</dt> 
 
<dt><b>--output</b> directory</dt> 
<dd>This option specifies the output directory where kernel and initramfs from the guest are written. <p>If not specified, the default output is the current directory.</p> </dd> 
<dt><b>--prefix</b> prefix</dt> 
<dd>This option specifies a prefix for the extracted files. <p>If a prefix is specified, then there will be a dash (&quot;-&quot;) after the prefix and before the rest of the file name; for example, a kernel in the guest like &quot;vmlinuz-3.19.0-20-generic&quot; is saved as &quot;mydistro-vmlinuz-3.19.0-20-generic&quot; when the prefix is &quot;mydistro&quot;.</p> <p>See also <i>--unversioned-names</i>.</p> </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t print ordinary progress messages.</dd> 
<dt><b>--unversioned-names</b></dt> 
<dd>This option affects the destination file name of extracted files. <p>If enabled, files will be saved locally just with the base name; for example, kernel and ramdisk in the guest like &quot;vmlinuz-3.19.0-20-generic&quot; and &quot;initrd.img-3.19.0-20-generic&quot; are saved respectively as &quot;vmlinuz&quot; and &quot;initrd.img&quot;.</p> <p>See also <i>--prefix</i>.</p> </dd> 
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
</dl> <h2>MACHINE READABLE OUTPUT</h2>
<p>The <i>--machine-readable</i> option can be used to make the output more machine friendly, which is useful when calling virt-get-kernel from other programs, GUIs etc.</p>
<p>Use the option on its own to query the capabilities of the virt-get-kernel binary. Typical output looks like this:</p>

<pre> $ virt-get-kernel --machine-readable
 virt-get-kernel
</pre>
<p>A list of features is printed, one per line, and the program exits with status 0.</p>
<p>It is possible to specify a format string for controlling the output; see &quot;ADVANCED MACHINE READABLE OUTPUT&quot; in <b>guestfs</b>(3).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>For other environment variables which affect all libguestfs programs, see &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3).</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b>virt-drivers</b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
