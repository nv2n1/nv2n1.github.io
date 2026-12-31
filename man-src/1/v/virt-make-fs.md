---

title: "virt-make-fs(1)"
name: "virt-make-fs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-make-fs/"
description: "virt-make-fs – Make a filesystem from a tar archive or files"
---

<p>virt-make-fs – Make a filesystem from a tar archive or files</p> <h2>SYNOPSIS</h2>
<pre><code> virt-make-fs [--options] input.tar output.img
 virt-make-fs [--options] input.tar.gz output.img
 virt-make-fs [--options] directory output.img</code></pre><h2>DESCRIPTION</h2>
<p>Virt-make-fs is a command line tool for creating a filesystem from a tar archive or some files in a directory. It is similar to tools like <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) and <b><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a></b>(1). Unlike those tools, it can create common filesystem types like ext2/3 or NTFS, which can be useful if you want to attach these filesystems to existing virtual machines (eg. to import large amounts of read-only data to a VM).</p>
<p>To create blank disks, use <b><a href="/docs/linux/man/1-virt-format/">virt-format</a></b>(1). To create complex layouts, use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>
<p>Basic usage is:</p>

<pre> virt-make-fs input output.img
</pre>
<p>where &quot;input&quot; is either a directory containing files that you want to add, or a tar archive (either uncompressed tar or gzip-compressed tar); and <i>output.img</i> is a disk image. The input type is detected automatically. The output disk image defaults to a raw ext2 sparse image unless you specify extra flags (see &quot;OPTIONS&quot; below).</p> <h3>FILESYSTEM TYPE</h3>
<p>The default filesystem type is &quot;ext2&quot;. Just about any filesystem type that libguestfs supports can be used (but <i>not</i> read-only formats like ISO9660). Here are some of the more common choices:</p>
<dl> 
<dt><i>ext3</i></dt> 
<dd>Note that ext3 filesystems contain a journal, typically 1-32 MB in size. If you are not going to use the filesystem in a way that requires the journal, then this is just wasted overhead.</dd> 
<dt><i>ntfs</i> or <i>vfat</i></dt> 
<dd>Useful if exporting data to a Windows guest.</dd> 
<dt><i>minix</i></dt> 
<dd>Lower overhead than &quot;ext2&quot;, but certain limitations on filename length and total filesystem size.</dd>
</dl>
<p><i>EXAMPLE</i></p>

<pre> virt-make-fs --type=minix input minixfs.img
</pre> <h3>TO PARTITION OR NOT TO PARTITION</h3>
<p>Optionally virt-make-fs can add a partition table to the output disk.</p>
<p>Adding a partition can make the disk image more compatible with certain virtualized operating systems which don't expect to see a filesystem directly located on a block device (Linux doesn't care and will happily handle both types).</p>
<p>On the other hand, if you have a partition table then the output image is no longer a straight filesystem. For example you cannot run <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) directly on a partitioned disk image. (However libguestfs tools such as <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) and <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1) can still be used).</p>
<p><i>EXAMPLE</i></p>
<p>Add an MBR partition:</p>

<pre> virt-make-fs --partition -- input disk.img
</pre>
<p>If the output disk image could be terabyte-sized or larger, it's better to use an EFI/GPT-compatible partition table:</p>

<pre> virt-make-fs --partition=gpt --size=+4T --format=qcow2 input disk.img
</pre> <h3>EXTRA SPACE</h3>
<p>Unlike formats such as tar and squashfs, a filesystem does not &quot;just fit&quot; the files that it contains, but might have extra space. Depending on how you are going to use the output, you might think this extra space is wasted and want to minimize it, or you might want to leave space so that more files can be added later. Virt-make-fs defaults to minimizing the extra space, but you can use the <i>--size</i> flag to leave space in the filesystem if you want it.</p>
<p>An alternative way to leave extra space but not make the output image any bigger is to use an alternative disk image format (instead of the default &quot;raw&quot; format). Using <i>--format=qcow2</i> will use the native qemu/KVM qcow2 image format (check your hypervisor supports this before using it). This allows you to choose a large <i>--size</i> but the extra space won't actually be allocated in the image until you try to store something in it.</p>
<p>Don’t forget that you can also use local commands including <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) and <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1) to resize existing filesystems, or rerun virt-make-fs to build another image from scratch.</p>
<p><i>EXAMPLE</i></p>

<pre> virt-make-fs --format=qcow2 --size=+200M input output.img
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
<dd>This parameter sets the sector size of the output disk image. <p>The default is 512 bytes.</p> <p>See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt><b>--floppy</b></dt> 
<dd>Create a virtual floppy disk. <p>Currently this preselects the size (1440K), partition type (MBR) and filesystem type (VFAT). In future it may also choose the geometry.</p> </dd> 
<dt><b>--size=</b>N</dt> 
 
<dt><b>--size=+</b>N</dt> 
 
<dt><b>-s</b> N</dt> 
 
<dt><b>-s</b> <b>+</b>N</dt> 
<dd>Use the <i>--size</i> (or <i>-s</i>) option to choose the size of the output image. <p>If this option is <i>not</i> given, then the output image will be just large enough to contain all the files, with not much wasted space.</p> <p>To choose a fixed size output disk, specify an absolute number followed by b/K/M/G/T/P/E to mean bytes, Kilobytes, Megabytes, Gigabytes, Terabytes, Petabytes or Exabytes. This must be large enough to contain all the input files, else you will get an error.</p> <p>To leave extra space, specify &quot;+&quot; (plus sign) and a number followed by b/K/M/G/T/P/E to mean bytes, Kilobytes, Megabytes, Gigabytes, Terabytes, Petabytes or Exabytes. For example: <i>--size=+200M</i> means enough space for the input files, and (approximately) an extra 200 MB free space.</p> <p>Note that virt-make-fs estimates free space, and therefore will not produce filesystems containing precisely the free space requested. (It is much more expensive and time-consuming to produce a filesystem which has precisely the desired free space).</p> </dd> 
<dt><b>--format=</b>FMT</dt> 
 
<dt><b>-F</b> FMT</dt> 
<dd>Choose the output disk image format. <p>The default is &quot;raw&quot; (raw sparse disk image).</p> </dd> 
<dt><b>--type=</b>FS</dt> 
 
<dt><b>-t</b> FS</dt> 
<dd>Choose the output filesystem type. <p>The default is &quot;ext2&quot;.</p> <p>Any filesystem which is supported read-write by libguestfs can be used here.</p> </dd> 
<dt><b>--label=</b>LABEL</dt> 
<dd>Set the filesystem label.</dd> 
<dt><b>--partition</b></dt> 
 
<dt><b>--partition=</b>PARTTYPE</dt> 
<dd>If specified, this flag adds an MBR partition table to the output disk image. <p>You can change the partition table type, eg. <i>--partition=gpt</i> for large disks.</p> <p>For MBR, virt-make-fs sets the partition type byte automatically.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable debugging information.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable libguestfs trace.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-format/">virt-format</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1), <b><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a></b>(1), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8), <b>guestfs</b>(3), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
