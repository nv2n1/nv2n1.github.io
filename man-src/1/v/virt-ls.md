---

title: "virt-ls(1)"
name: "virt-ls"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-ls/"
description: "virt-ls – List files in a virtual machine"
---

<p>virt-ls – List files in a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-ls [--options] -d domname directory [directory ...]
 virt-ls [--options] -a disk.img [-a disk.img ...] directory [directory ...]</code></pre><p>Old style:</p><pre><code> virt-ls [--options] domname directory
 virt-ls [--options] disk.img [disk.img ...] directory</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-ls&quot; lists filenames, file sizes, checksums, extended attributes and more from a virtual machine or disk image.</p>
<p>Multiple directory names can be given, in which case the output from each is concatenated.</p>
<p>To list directories from a libvirt guest use the <i>-d</i> option to specify the name of the guest. For a disk image, use the <i>-a</i> option.</p>
<p>&quot;virt-ls&quot; can do many simple file listings. For more complicated cases you may need to use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), or write a program directly to the <b>guestfs</b>(3) API.</p> <h2>EXAMPLES</h2>
<p>Get a list of all files and directories in a virtual machine:</p>

<pre> virt-ls -R -d guest /
</pre>
<p>List all setuid or setgid programs in a Linux virtual machine:</p>

<pre> virt-ls -lR -d guest / | grep '^- [42]'
</pre>
<p>List all public-writable directories in a Linux virtual machine:</p>

<pre> virt-ls -lR -d guest / | grep '^d ...7'
</pre>
<p>List all Unix domain sockets in a Linux virtual machine:</p>

<pre> virt-ls -lR -d guest / | grep '^s'
</pre>
<p>List all regular files with filenames ending in ‘.png’:</p>

<pre> virt-ls -lR -d guest / | grep -i '^-.*\.png$'
</pre>
<p>To display files larger than 10MB in home directories:</p>

<pre> virt-ls -lR -d guest /home | awk '$3 &gt; 10*1024*1024'
</pre>
<p>Find everything modified in the last 7 days:</p>

<pre> virt-ls -lR -d guest --time-days / | awk '$6 &lt;= 7'
</pre>
<p>Find regular files modified in the last 24 hours:</p>

<pre> virt-ls -lR -d guest --time-days / | grep '^-' | awk '$6 &lt; 1'
</pre> <h3>DIFFERENCES IN SNAPSHOTS AND BACKING FILES</h3>
<p>Although it is possible to use virt-ls to look for differences, since libguestfs ≥ 1.26 a new tool is available called <b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1).</p> <h2>OUTPUT MODES</h2>
<p>&quot;virt-ls&quot; has four output modes, controlled by different combinations of the <i>-l</i> and <i>-R</i> options.</p> <h3>SIMPLE LISTING</h3>
<p>A simple listing is like the ordinary <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) command:</p>

<pre> $ virt-ls -d guest /
 bin
 boot
 [etc.]
</pre> <h3>LONG LISTING</h3>
<p>With the <i>-l</i> (<i>--long</i>) option, the output is like the &quot;ls -l&quot; command (more specifically, like the &quot;guestfs_ll&quot; function).</p>

<pre> $ virt-ls -l -d guest /
 total 204
 dr-xr-xr-x.   2 root root   4096 2009-08-25 19:06 bin
 dr-xr-xr-x.   5 root root   3072 2009-08-25 19:06 boot
 [etc.]
</pre>
<p>Note that while this is useful for displaying a directory, do not try parsing this output in another program. Use &quot;RECURSIVE LONG LISTING&quot; instead.</p> <h3>RECURSIVE LISTING</h3>
<p>With the <i>-R</i> (<i>--recursive</i>) option, &quot;virt-ls&quot; lists the names of files and directories recursively:</p>

<pre> $ virt-ls -R -d guest /tmp
 foo
 foo/bar
 [etc.]
</pre>
<p>To generate this output, &quot;virt-ls&quot; runs the &quot;guestfs_find0&quot; function and converts &quot;\0&quot; characters to &quot;\n&quot;.</p> <h3>RECURSIVE LONG LISTING</h3>
<p>Using <i>-lR</i> options together changes the output to display directories recursively, with file stats, and optionally other features such as checksums and extended attributes.</p>
<p>Most of the interesting features of &quot;virt-ls&quot; are only available when using <i>-lR</i> mode.</p>
<p>The fields are normally space-separated. Filenames are <b>not</b> quoted, so you cannot use the output in another program (because filenames can contain spaces and other unsafe characters). If the guest was untrusted and someone knew you were using &quot;virt-ls&quot; to analyze the guest, they could play tricks on you by creating filenames with embedded newline characters. To <b>safely</b> parse the output in another program, use the <i>--csv</i> (Comma-Separated Values) option.</p>
<p>Note that this output format is completely unrelated to the &quot;ls -lR&quot; command.</p>

<pre> $ virt-ls -lR -d guest /bin
 d 0555       4096 /bin
 - 0755        123 /bin/alsaunmute
 - 0755      28328 /bin/arch
 l 0777          4 /bin/awk -&gt; gawk
 - 0755      27216 /bin/basename
 - 0755     943360 /bin/bash
 [etc.]
</pre>
<p>These basic fields are always shown:</p>
<dl> 
<dt>type</dt> 
<dd>The file type, one of: &quot;-&quot; (regular file), &quot;d&quot; (directory), &quot;c&quot; (character device), &quot;b&quot; (block device), &quot;p&quot; (named pipe), &quot;l&quot; (symbolic link), &quot;s&quot; (socket) or &quot;u&quot; (unknown).</dd> 
<dt>permissions</dt> 
<dd>The Unix permissions, displayed as a 4 digit octal number.</dd> 
<dt>size</dt> 
<dd>The size of the file. This is shown in bytes unless <i>-h</i> or <i>--human-readable</i> option is given, in which case this is shown as a human-readable number.</dd> 
<dt>path</dt> 
<dd>The full path of the file or directory.</dd> 
<dt>link</dt> 
<dd>For symbolic links only, the link target.</dd>
</dl>
<p>In <i>-lR</i> mode, additional command line options enable the display of more fields.</p>
<p>With the <i>--uids</i> flag, these additional fields are displayed before the path:</p>
<dl> 
<dt>uid</dt> 
 
<dt>gid</dt> 
<dd>The UID and GID of the owner of the file (displayed numerically). Note these only make sense in the context of a Unix-like guest.</dd>
</dl>
<p>With the <i>--times</i> flag, these additional fields are displayed:</p>
<dl> 
<dt>atime</dt> 
<dd>The time of last access.</dd> 
<dt>mtime</dt> 
<dd>The time of last modification.</dd> 
<dt>ctime</dt> 
<dd>The time of last status change.</dd>
</dl>
<p>The time fields are displayed as string dates and times, unless one of the <i>--time-t</i>, <i>--time-relative</i> or <i>--time-days</i> flags is given.</p>
<p>With the <i>--extra-stats</i> flag, these additional fields are displayed:</p>
<dl> 
<dt>device</dt> 
<dd>The device containing the file (displayed as major:minor). This may not match devices as known to the guest.</dd> 
<dt>inode</dt> 
<dd>The inode number.</dd> 
<dt>nlink</dt> 
<dd>The number of hard links.</dd> 
<dt>rdev</dt> 
<dd>For block and char special files, the device (displayed as major:minor).</dd> 
<dt>blocks</dt> 
<dd>The number of 512 byte blocks allocated to the file.</dd>
</dl>
<p>With the <i>--checksum</i> flag, the checksum of the file contents is shown (only for regular files). Computing file checksums can take a considerable amount of time.</p> <h2>OPTIONS</h2>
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
<dt><b>--checksum</b></dt> 
 
<dt><b>--checksum=crc|md5|sha1|sha224|sha256|sha384|sha512</b></dt> 
<dd>Display checksum over file contents for regular files. With no argument, this defaults to using <i>md5</i>. Using an argument, you can select the checksum type to use. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Write out the results in CSV format (comma-separated values). This format can be imported easily into databases and spreadsheets, but read &quot;NOTE ABOUT CSV FORMAT&quot; below.</dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-ls normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--extra-stats</b></dt> 
<dd>Display extra stats. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-ls --format=raw -a disk.img /dir
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-ls --format=raw -a disk.img --format -a another.img /dir
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--human-readable</b></dt> 
<dd>Display file sizes in human-readable format. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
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
<dt><b>-l</b></dt> 
 
<dt><b>--long</b></dt> 
 
<dt><b>-R</b></dt> 
 
<dt><b>--recursive</b></dt> 
<dd>Select the mode. With neither of these options, &quot;virt-ls&quot; produces a simple, flat list of the files in the named directory. See &quot;SIMPLE LISTING&quot;. <p>&quot;virt-ls -l&quot; produces a &quot;long listing&quot;, which shows more detail. See &quot;LONG LISTING&quot;.</p> <p>&quot;virt-ls -R&quot; produces a recursive list of files starting at the named directory. See &quot;RECURSIVE LISTING&quot;.</p> <p>&quot;virt-ls -lR&quot; produces a recursive long listing which can be more easily parsed. See &quot;RECURSIVE LONG LISTING&quot;.</p> </dd> 
<dt><b>--times</b></dt> 
<dd>Display time fields. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>--time-days</b></dt> 
<dd>Display time fields as days before now (negative if in the future). <p>Note that 0 in output means &quot;up to 1 day before now&quot;, or that the age of the file is between 0 and 86399 seconds.</p> <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>--time-relative</b></dt> 
<dd>Display time fields as seconds before now (negative if in the future). <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>--time-t</b></dt> 
<dd>Display time fields as seconds since the Unix epoch. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>--uids</b></dt> 
<dd>Display UID and GID fields. <p>This option only has effect in <i>-lR</i> output mode. See &quot;RECURSIVE LONG LISTING&quot; above.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>OLD-STYLE COMMAND LINE ARGUMENTS</h2>
<p>Previous versions of virt-ls allowed you to write either:</p>

<pre> virt-ls disk.img [disk.img ...] /dir
</pre>
<p>or</p>

<pre> virt-ls guestname /dir
</pre>
<p>whereas in this version you should use <i>-a</i> or <i>-d</i> respectively to avoid the confusing case where a disk image might have the same name as a guest.</p>
<p>For compatibility the old style is still supported.</p> <h2>NOTE ABOUT CSV FORMAT</h2>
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
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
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
