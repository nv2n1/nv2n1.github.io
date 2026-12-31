---

title: "virt-diff(1)"
name: "virt-diff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-diff/"
description: "virt-diff – Differences between files in two virtual machines"
---

<p>virt-diff – Differences between files in two virtual machines</p> <h2>SYNOPSIS</h2>
<pre><code> virt-diff [--options] -d domain1 -D domain2
 virt-diff [--options] -a disk1.img [-a ...] -A disk2.img [-A ...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-diff&quot; lists the differences between files in two virtual machines or disk images. The usual use case is to show the changes in a VM after it has been running for a while, by taking a snapshot, running the VM, and then using this tool to show what changed between the new VM state and the old snapshot.</p>
<p>This tool will find differences in filenames, file sizes, checksums, extended attributes, file content and more from a virtual machine or disk image. However it <b>does not</b> look at the boot loader, unused space between partitions or within filesystems, &quot;hidden&quot; sectors and so on. In other words, it is not a security or forensics tool.</p>
<p>To specify two guests, you have to use the <i>-a</i> or <i>-d</i> option(s) for the first guest, and the <i>-A</i> or <i>-D</i> option(s) for the second guest. The common case is:</p>

<pre> virt-diff -a old.img -A new.img
</pre>
<p>or using names known to libvirt:</p>

<pre> virt-diff -d oldguest -D newguest
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from the first virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--all</b></dt> 
<dd>Same as <i>--extra-stats</i> <i>--times</i> <i>--uids</i> <i>--xattrs</i>.</dd> 
<dt><b>--atime</b></dt> 
<dd>The default is to ignore changes in file access times, since those are unlikely to be interesting. Using this flag shows atime differences as well.</dd> 
<dt><b>-A</b> file</dt> 
 
<dt><b>-A</b> URI</dt> 
<dd>Add a disk image from the second virtual machine.</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>--checksum</b></dt> 
 
<dt><b>--checksum=crc|md5|sha1|sha224|sha256|sha384|sha512</b></dt> 
<dd>Use a checksum over file contents to detect when regular files have changed content. <p>With no argument, this defaults to using <i>md5</i>. Using an argument, you can select the checksum type to use. If the flag is omitted then file times and size are used to determine if a file has changed.</p> </dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Write out the results in CSV format (comma-separated values). This format can be imported easily into databases and spreadsheets, but read &quot;NOTE ABOUT CSV FORMAT&quot; below.</dd> 
<dt><b>--dir-links</b></dt> 
<dd>The default is to ignore changes in the number of links in directory entries, since those are unlikely to be interesting. Using this flag shows changes to the nlink field of directories.</dd> 
<dt><b>--dir-times</b></dt> 
<dd>The default is to ignore changed times on directory entries, since those are unlikely to be interesting. Using this flag shows changes to the time fields of directories.</dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest, as the first guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>-D</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest, as the second guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-diff normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--extra-stats</b></dt> 
<dd>Display extra stats.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i>/<i>-A</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i>/<i>-A</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i>/<i>-A</i> options. <p>For example:</p>  <pre> virt-diff --format=raw -a disk.img [...]
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-diff --format=raw -a disk.img --format -a another.img [...]
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--human-readable</b></dt> 
<dd>Display file sizes in human-readable format.</dd> 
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
<dt><b>--times</b></dt> 
<dd>Display time fields.</dd> 
<dt><b>--time-days</b></dt> 
<dd>Display time fields as days before now (negative if in the future). <p>Note that 0 in output means &quot;up to 1 day before now&quot;, or that the age of the file is between 0 and 86399 seconds.</p> </dd> 
<dt><b>--time-relative</b></dt> 
<dd>Display time fields as seconds before now (negative if in the future).</dd> 
<dt><b>--time-t</b></dt> 
<dd>Display time fields as seconds since the Unix epoch.</dd> 
<dt><b>--uids</b></dt> 
<dd>Display UID and GID fields.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd> 
<dt><b>--xattrs</b></dt> 
<dd>Display extended attributes.</dd>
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
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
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
