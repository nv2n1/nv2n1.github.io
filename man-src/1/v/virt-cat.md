---

title: "virt-cat(1)"
name: "virt-cat"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-cat/"
description: "virt-cat – Display files in a virtual machine"
---

<p>virt-cat – Display files in a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-cat [--options] -d domname file [file ...]
 virt-cat [--options] -a disk.img [-a disk.img ...] file [file ...]</code></pre><p>Old-style:</p><pre><code> virt-cat domname file
 virt-cat disk.img file</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-cat&quot; is a command line tool to display the contents of &quot;file&quot; where &quot;file&quot; exists in the named virtual machine (or disk image).</p>
<p>Multiple filenames can be given, in which case they are concatenated together. Each filename must be a full path, starting at the root directory (starting with '/').</p>
<p>&quot;virt-cat&quot; can be used to quickly view a file. To edit a file, use &quot;virt-edit&quot;. For more complex cases you should look at the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) tool (see &quot;USING GUESTFISH&quot; below).</p> <h2>EXAMPLES</h2>
<p>Display <i>/etc/fstab</i> file from inside the libvirt VM called &quot;mydomain&quot;:</p>

<pre> virt-cat -d mydomain /etc/fstab
</pre>
<p>Find out what packages were recently installed:</p>

<pre> virt-cat -d mydomain /var/log/yum.log | tail
</pre>
<p>Find out who is logged on inside a virtual machine:</p>

<pre> virt-cat -d mydomain /var/run/utmp &gt; /tmp/utmp
 who /tmp/utmp
</pre>
<p>or who was logged on:</p>

<pre> virt-cat -d mydomain /var/log/wtmp &gt; /tmp/wtmp
 last -f /tmp/wtmp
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
<dd>When prompting for keys and passphrases, virt-cat normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-cat --format=raw -a disk.img file
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-cat --format=raw -a disk.img --format -a another.img file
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
</dl> <h2>OLD-STYLE COMMAND LINE ARGUMENTS</h2>
<p>Previous versions of virt-cat allowed you to write either:</p>

<pre> virt-cat disk.img [disk.img ...] file
</pre>
<p>or</p>

<pre> virt-cat guestname file
</pre>
<p>whereas in this version you should use <i>-a</i> or <i>-d</i> respectively to avoid the confusing case where a disk image might have the same name as a guest.</p>
<p>For compatibility the old style is still supported.</p> <h2>LOG FILES</h2>
<p>To list out the log files from guests, see the related tool <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1). It understands binary log formats such as the systemd journal.</p>
<p>To follow (tail) text log files, use <b>virt-tail</b>(1).</p> <h2>WINDOWS PATHS</h2>
<p>&quot;virt-cat&quot; has a limited ability to understand Windows drive letters and paths (eg. <i>E:\foo\bar.txt</i>).</p>
<p>If and only if the guest is running Windows then:</p>
<ul> <li>Drive letter prefixes like &quot;C:&quot; are resolved against the Windows Registry to the correct filesystem.</li> <li>Any backslash (&quot;\&quot;) characters in the path are replaced with forward slashes so that libguestfs can process it.</li> <li>The path is resolved case insensitively to locate the file that should be displayed.</li>
</ul>
<p>There are some known shortcomings:</p>
<ul> <li>Some NTFS symbolic links may not be followed correctly.</li> <li>NTFS junction points that cross filesystems are not followed.</li>
</ul> <h2>USING GUESTFISH</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) is a more powerful, lower level tool which you can use when &quot;virt-cat&quot; doesn't work.</p>
<p>Using &quot;virt-cat&quot; is approximately equivalent to doing:</p>

<pre> guestfish --ro -i -d domname download file -
</pre>
<p>where &quot;domname&quot; is the name of the libvirt guest, and &quot;file&quot; is the full path to the file. Note the final &quot;-&quot; (meaning &quot;output to stdout&quot;).</p>
<p>The command above uses libguestfs’s guest inspection feature and so does not work on guests that libguestfs cannot inspect, or on things like arbitrary disk images that don't contain guests. To display a file from a disk image directly, use:</p>

<pre> guestfish --ro -a disk.img -m /dev/sda1 download file -
</pre>
<p>where <i>disk.img</i> is the disk image, <i>/dev/sda1</i> is the filesystem within the disk image, and &quot;file&quot; is the full path to the file.</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-log/">virt-log</a></b>(1), <b>virt-tail</b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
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
