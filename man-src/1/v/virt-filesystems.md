---

title: "virt-filesystems(1)"
name: "virt-filesystems"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-filesystems/"
description: "virt-filesystems – List filesystems, partitions, block devices, LVM in a virtual machine or disk image"
---

<p>virt-filesystems – List filesystems, partitions, block devices, LVM in a virtual machine or disk image</p> <h2>SYNOPSIS</h2>
<pre><code> virt-filesystems [--options] -d domname
 virt-filesystems [--options] -a disk.img [-a disk.img ...]</code></pre><h2>DESCRIPTION</h2>
<p>This tool allows you to discover filesystems, partitions, logical volumes, and their sizes in a disk image or virtual machine. It is a replacement for <b><a href="/docs/linux/man/1-virt-list-filesystems/">virt-list-filesystems</a></b>(1) and <b><a href="/docs/linux/man/1-virt-list-partitions/">virt-list-partitions</a></b>(1).</p>
<p>One use for this tool is from shell scripts to iterate over all filesystems from a disk image:</p>

<pre> for fs in $(virt-filesystems -a disk.img); do
   # ...
 done
</pre>
<p>Another use is to list partitions before using another tool to modify those partitions (such as <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1)). If you are curious about what an unknown disk image contains, use this tool along with <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1).</p>
<p>Various command line options control what this program displays. You need to give either <i>-a</i> or <i>-d</i> options to specify the disk image or libvirt guest respectively. If you just specify that then the program shows filesystems found, one per line, like this:</p>

<pre> $ virt-filesystems -a disk.img
 /dev/sda1
 /dev/vg_guest/lv_root
</pre>
<p>If you add <i>-l</i> or <i>--long</i> then the output includes extra information:</p>

<pre> $ virt-filesystems -a disk.img -l
 Name                   Type         VFS   Label  Size
 /dev/sda1              filesystem   ext4  boot   524288000
 /dev/vg_guest/lv_root  filesystem   ext4  root   10212081664
</pre>
<p>If you add <i>--extra</i> then non-mountable (swap, unknown) filesystems are shown as well:</p>

<pre> $ virt-filesystems -a disk.img --extra
 /dev/sda1
 /dev/vg_guest/lv_root
 /dev/vg_guest/lv_swap
 /dev/vg_guest/lv_data
</pre>
<p>If you add <i>--partitions</i> then partitions are shown instead of filesystems:</p>

<pre> $ virt-filesystems -a disk.img --partitions
 /dev/sda1
 /dev/sda2
</pre>
<p>Similarly you can use <i>--logical-volumes</i>, <i>--volume-groups</i>, <i>--physical-volumes</i>, <i>--block-devices</i> to list those items.</p>
<p>You can use these options in combination as well (if you want a combination including filesystems, you have to add <i>--filesystems</i>). Notice that some items fall into several categories (eg. <i>/dev/sda1</i> might be both a partition and a filesystem). These items are listed several times. To get a list which includes absolutely everything that virt-filesystems knows about, use the <i>--all</i> option.</p>
<p>UUIDs (because they are quite long) are not shown by default. Add the <i>--uuid</i> option to display device and filesystem UUIDs in the long output.</p>
<p><i>--all --long --uuid</i> is a useful combination to display all possible information about everything.</p>

<pre> $ virt-filesystems -a win.img --all --long --uuid -h
 Name      Type       VFS  Label           Size Parent   UUID
 /dev/sda1 filesystem ntfs System Reserved 100M -        F81C92571C92112C
 /dev/sda2 filesystem ntfs -               20G  -        F2E8996AE8992E3B
 /dev/sda1 partition  -    -               100M /dev/sda -
 /dev/sda2 partition  -    -               20G  /dev/sda -
 /dev/sda  device     -    -               20G  -        -
</pre>
<p>For machine-readable output, use <i>--csv</i> to get Comma-Separated Values.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a URI</b></dt> 
 
<dt><b>--add URI</b></dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--all</b></dt> 
<dd>Display everything. This is currently the same as specifying these options: <i>--filesystems</i>, <i>--extra</i>, <i>--partitions</i>, <i>--block-devices</i>, <i>--logical-volumes</i>, <i>--volume-groups</i>, <i>--physical-volumes</i>. (More may be added to this list in future). <p>See also <i>--long</i>.</p> </dd> 
<dt><b>--blkdevs</b></dt> 
 
<dt><b>--block-devices</b></dt> 
<dd>Display block devices.</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Write out the results in CSV format (comma-separated values). This format can be imported easily into databases and spreadsheets, but read &quot;NOTE ABOUT CSV FORMAT&quot; below.</dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-filesystems normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--extra</b></dt> 
<dd>This causes filesystems that are not ordinary, mountable filesystems to be displayed. This category includes swapspace, and filesystems that are empty or contain unknown data. <p>This option implies <i>--filesystems</i>.</p> </dd> 
<dt><b>--filesystems</b></dt> 
<dd>Display mountable filesystems. If no display option was selected then this option is implied. <p>With <i>--extra</i>, non-mountable filesystems are shown too.</p> </dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-filesystems --format=raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-filesystems --format=raw -a disk.img --format -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>--fs-version</b></dt> 
 
<dt><b>--fs-versions</b></dt> 
<dd>In <i>--long</i> mode, display the filesystem version. Currently this only has any effect for XFS, displaying either 4 (for XFS v4) or 5 (for XFS v5). XFS v4 support will be removed from Linux in 2030.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--human-readable</b></dt> 
<dd>In <i>--long</i> mode, display sizes in human-readable format.</dd> 
<dt><b>--keys-from-stdin</b></dt> 
<dd>Read key or passphrase parameters from stdin. The default is to try to read passphrases from the user by opening <i>/dev/tty</i>. <p>If there are multiple encrypted devices then you may need to supply multiple keys on stdin, one per line.</p> </dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--long</b></dt> 
<dd>Display extra columns of data (&quot;long format&quot;). <p>A title row is added unless you also specify <i>--no-title</i>.</p> <p>The extra columns displayed depend on what output you select, and the ordering of columns may change in future versions. Use the title row, <i>--csv</i> output and/or <b>csvtool</b>(1) to match columns to data in external programs.</p> <p>Use <i>-h</i> if you want sizes to be displayed in human-readable format. The default is to show raw numbers of <i>bytes</i>.</p> <p>Use <i>--fs-version</i> to display filesystem versions.</p> <p>Use <i>--uuid</i> to display UUIDs.</p> </dd> 
<dt><b>--lvs</b></dt> 
 
<dt><b>--logvols</b></dt> 
 
<dt><b>--logical-volumes</b></dt> 
<dd>Display LVM logical volumes. In this mode, these are displayed irrespective of whether the LVs contain filesystems.</dd> 
<dt><b>--no-title</b></dt> 
<dd>In <i>--long</i> mode, don’t add a title row. <p>Note that the order of the columns is not fixed, and may change in future versions of virt-filesystems, so using this option may give you unexpected surprises.</p> </dd> 
<dt><b>--parts</b></dt> 
 
<dt><b>--partitions</b></dt> 
<dd>Display partitions. In this mode, these are displayed irrespective of whether the partitions contain filesystems.</dd> 
<dt><b>--pvs</b></dt> 
 
<dt><b>--physvols</b></dt> 
 
<dt><b>--physical-volumes</b></dt> 
<dd>Display LVM physical volumes.</dd> 
<dt><b>--uuid</b></dt> 
 
<dt><b>--uuids</b></dt> 
<dd>In <i>--long</i> mode, display UUIDs as well.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--vgs</b></dt> 
 
<dt><b>--volgroups</b></dt> 
 
<dt><b>--volume-groups</b></dt> 
<dd>Display LVM volume groups.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>COLUMNS</h2>
<p>Note that columns in the output are subject to reordering and change in future versions of this tool.</p>
<dl> 
<dt><b>Name</b></dt> 
<dd>The filesystem, partition, block device or LVM name. <p>For device and partition names these are displayed as canonical libguestfs names, so that for example <i>/dev/sda2</i> is the second partition on the first device.</p> <p>If the <i>--long</i> option is <b>not</b> specified, then only the name column is shown in the output.</p> </dd> 
<dt><b>Type</b></dt> 
<dd>The object type, for example &quot;filesystem&quot;, &quot;lv&quot;, &quot;device&quot; etc.</dd> 
<dt><b>VFS</b></dt> 
<dd>If there is a filesystem, then this column displays the filesystem type if one could be detected, eg. &quot;ext4&quot;.</dd> 
<dt><b>Label</b></dt> 
<dd>If the object has a label (used for identifying and mounting filesystems) then this column contains the label.</dd> 
<dt><b>MBR</b></dt> 
<dd>The partition type byte, displayed as a two digit hexadecimal number. A comprehensive list of partition types can be found here: http://www.win.tue.nl/~aeb/partitions/partition_types-1.html <p>This is only applicable for DOS (MBR) partitions.</p> </dd> 
<dt><b>Size</b></dt> 
<dd>The size of the object in bytes. If the <i>--human</i> option is used then the size is displayed in a human-readable form.</dd> 
<dt><b>Parent</b></dt> 
<dd>The parent column records the parent relationship between objects. <p>For example, if the object is a partition, then this column contains the name of the containing device. If the object is a logical volume, then this column is the name of the volume group.</p> <p>If there is more than one parent, then this column is (internal to the column) a comma-separated list, eg. &quot;/dev/sda,/dev/sdb&quot;.</p> </dd> 
<dt><b>UUID</b></dt> 
<dd>If the object has a UUID (used for identifying and mounting filesystems and block devices) then this column contains the UUID as a string. <p>The UUID is only displayed if the <i>--uuid</i> option is given.</p> </dd>
</dl> <h2>NOTE ABOUT CSV FORMAT</h2>
<p>Comma-separated values (CSV) is a deceptive format. It <i>seems</i> like it should be easy to parse, but it is definitely not easy to parse.</p>
<p>Myth: Just split fields at commas. Reality: This does <i>not</i> work reliably. This example has two columns:</p>

<pre> &quot;foo,bar&quot;,baz
</pre>
<p>Myth: Read the file one line at a time. Reality: This does <i>not</i> work reliably. This example has one row:</p>

<pre> &quot;foo
 bar&quot;,baz
</pre>
<p>For shell scripts, use &quot;csvtool&quot; (https://github.com/Chris00/ocaml-csv also packaged in major Linux distributions).</p>
<p>For other languages, use a CSV processing library (eg. &quot;Text::CSV&quot; for Perl or Python’s built-in csv library).</p>
<p>Most spreadsheets and databases can import CSV directly.</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1), <b>virt-drivers</b>(1), <b><a href="/docs/linux/man/1-virt-list-filesystems/">virt-list-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-list-partitions/">virt-list-partitions</a></b>(1), <b>csvtool</b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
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
