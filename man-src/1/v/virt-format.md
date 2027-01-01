---

title: "virt-format(1)"
name: "virt-format"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-format/"
description: "virt-format – Erase and make a blank disk"
---

<p>virt-format – Erase and make a blank disk</p> <h2>SYNOPSIS</h2>
<pre><code> virt-format [--options] -a disk.img [-a disk.img ...]</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-format&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>Virt-format takes an existing disk file (or it can be a host partition, LV etc), <b>erases all data on it</b>, and formats it as a blank disk. It can optionally create partition tables, empty filesystems, logical volumes and more.</p>
<p>To create a disk containing data, you may be better to use <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1). If you are creating a blank disk to use in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), you should instead use the guestfish <i>-N</i> option.</p>
<p>Normal usage would be something like this:</p>

<pre> virt-format -a disk.qcow
</pre>
<p>or this:</p>

<pre> virt-format -a /dev/VG/LV
</pre>
<p><i>disk.qcow</i> or <i>/dev/VG/LV</i> must exist already. <b>Any data on these</b> <b>disks will be erased by these commands</b>. These commands will create a single empty partition covering the whole disk, with no filesystem inside it.</p>
<p>Additional parameters can be used to control the creation of partitions, filesystems, etc. The most commonly used options are:</p>
<dl> 
<dt><b>--filesystem=[ext3|ntfs|vfat|...]</b></dt> 
<dd>Create an empty filesystem (&quot;ext3&quot;, &quot;ntfs&quot; etc) inside the partition.</dd> 
<dt><b>--lvm[=/dev/VG/LV]</b></dt> 
<dd>Create a Linux LVM2 logical volume on the disk. When used with <i>--filesystem</i>, the filesystem is created inside the LV.</dd>
</dl>
<p>For more information about these and other options, see &quot;OPTIONS&quot; below.</p>
<p>The format of the disk is normally auto-detected, but you can also force it by using the <i>--format</i> option (q.v.). In situations where you do not trust the existing content of the disk, then it is advisable to use this option to avoid possible exploits.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i>, a disk image, host partition, LV, external USB disk, etc. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> <p><b>Any existing data on the disk is erased.</b></p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>--filesystem=ext3|ntfs|vfat|...</b></dt> 
<dd>Create an empty filesystem of the specified type. Many filesystem types are supported by libguestfs.</dd> 
<dt><b>--filesystem=none</b></dt> 
<dd>Create no filesystem. This is the default.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-format --format=raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-format --format=raw -a disk.img --format -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>--label=</b>LABEL</dt> 
<dd>Set the filesystem label.</dd> 
<dt><b>--lvm=/dev/</b><b><i>VG</i></b><b>/</b><b><i>LV</i></b></dt> 
<dd>Create a Linux LVM2 logical volume called <i>/dev/VG/LV</i>. You can change the name of the volume group and logical volume.</dd> 
<dt><b>--lvm</b></dt> 
<dd>Create a Linux LVM2 logical volume with the default name (<i>/dev/VG/LV</i>).</dd> 
<dt><b>--lvm=none</b></dt> 
<dd>Create no logical volume. This is the default.</dd> 
<dt><b>--partition</b></dt> 
<dd>Create either an MBR or GPT partition covering the whole disk. MBR is chosen if the disk size is &lt; 2 TB, GPT if ≥ 2 TB. <p>This is the default.</p> </dd> 
<dt><b>--partition=gpt</b></dt> 
<dd>Create a GPT partition.</dd> 
<dt><b>--partition=mbr</b></dt> 
<dd>Create an MBR partition.</dd> 
<dt><b>--partition=none</b></dt> 
<dd>Create no partition table. Note that Windows may not be able to see these disks.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--wipe</b></dt> 
<dd>Normally virt-format does not wipe data from the disk (because that takes a long time). Thus if there is data on the disk, it is only hidden and partially overwritten by virt-format, and it might be recovered by disk editing tools. <p>If you use this option, virt-format writes zeroes over the whole disk so that previous data is not recoverable.</p> </dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>This program returns 0 on success, or 1 on failure.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
