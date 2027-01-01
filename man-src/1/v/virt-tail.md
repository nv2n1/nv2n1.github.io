---
title: "virt-tail(1)"
name: "virt-tail"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-tail/"
description: "virt-tail – Follow (tail) files in a virtual machine"
---

<p>virt-tail – Follow (tail) files in a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-tail [--options] -d domname file [file ...]
 virt-tail [--options] -a disk.img [-a disk.img ...] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-tail&quot; is a command line tool to follow (tail) the contents of &quot;file&quot; where &quot;file&quot; exists in the named virtual machine (or disk image). It is similar to the ordinary command &quot;tail -f&quot;.</p>
<p>Multiple filenames can be given, in which case each is followed separately. Each filename must be a full path, starting at the root directory (starting with '/').</p>
<p>The command keeps running until:</p>
<ul> <li>The user presses the ^C or an interrupt signal is received.</li> <li>None of the listed files was found in the guest, or they all get deleted.</li> <li>There is an unrecoverable error.</li>
</ul> <h2>EXAMPLE</h2>
<p>Follow <i>/var/log/messages</i> inside a virtual machine called &quot;mydomain&quot;:</p>

<pre> virt-tail -d mydomain /var/log/messages
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a URI</b></dt> 
 
<dt><b>--add URI</b></dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-tail normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--follow</b></dt> 
<dd>This option is ignored. virt-tail always behaves like <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) <i>-f</i>. You don't need to specify the <i>-f</i> option.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-tail --format=raw -a disk.img file
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-tail --format=raw -a disk.img --format -a another.img file
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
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
<dt><b>-m</b> dev[:mountpoint[:options[:fstype]]]</dt> 
 
<dt><b>--mount</b> dev[:mountpoint[:options[:fstype]]]</dt> 
<dd>Mount the named partition or logical volume on the given mountpoint. <p>If the mountpoint is omitted, it defaults to <i>/</i>.</p> <p>Specifying any mountpoint disables the inspection of the guest and the mount of its root and all of its mountpoints, so make sure to mount all the mountpoints needed to work with the filenames given as arguments.</p> <p>If you don’t know what filesystems a disk image contains, you can either run guestfish without this option, then list the partitions, filesystems and LVs available (see &quot;list-partitions&quot;, &quot;list-filesystems&quot; and &quot;lvs&quot; commands), or you can use the <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) program.</p> <p>The third (and rarely used) part of the mount parameter is the list of mount options used to mount the underlying filesystem. If this is not given, then the mount options are either the empty string or &quot;ro&quot; (the latter if the <i>--ro</i> flag is used). By specifying the mount options, you override this default choice. Probably the only time you would use this is to enable ACLs and/or extended attributes if the filesystem can support them:</p>  <pre> -m /dev/sda1:/:acl,user_xattr
    </pre> <p>Using this flag is equivalent to using the &quot;mount-options&quot; command.</p> <p>The fourth part of the parameter is the filesystem driver to use, such as &quot;ext3&quot; or &quot;ntfs&quot;. This is rarely needed, but can be useful if multiple drivers are valid for a filesystem (eg: &quot;ext2&quot; and &quot;ext3&quot;), or if libguestfs misidentifies a filesystem.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>LOG FILES</h2>
<p>To list out the log files from guests, see the related tool <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1). It understands binary log formats such as the systemd journal.</p> <h2>WINDOWS PATHS</h2>
<p>&quot;virt-tail&quot; has a limited ability to understand Windows drive letters and paths (eg. <i>E:\foo\bar.txt</i>).</p>
<p>If and only if the guest is running Windows then:</p>
<ul> <li>Drive letter prefixes like &quot;C:&quot; are resolved against the Windows Registry to the correct filesystem.</li> <li>Any backslash (&quot;\&quot;) characters in the path are replaced with forward slashes so that libguestfs can process it.</li> <li>The path is resolved case insensitively to locate the file that should be displayed.</li>
</ul>
<p>There are some known shortcomings:</p>
<ul> <li>Some NTFS symbolic links may not be followed correctly.</li> <li>NTFS junction points that cross filesystems are not followed.</li>
</ul> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
