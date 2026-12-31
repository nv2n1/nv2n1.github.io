---

title: "virt-edit(1)"
name: "virt-edit"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-edit/"
description: "virt-edit – Edit a file in a virtual machine"
---

<p>virt-edit – Edit a file in a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-edit [--options] -d domname file [file ...]
 virt-edit [--options] -a disk.img [-a disk.img ...] file [file ...]
 virt-edit [-d domname|-a disk.img] file -e 'expr'</code></pre><p>Old-style:</p><pre><code> virt-edit domname file
 virt-edit disk.img [disk.img ...] file</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-edit&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>&quot;virt-edit&quot; is a command line tool to edit &quot;file&quot; where each &quot;file&quot; exists in the named virtual machine (or disk image).</p>
<p>Multiple filenames can be given, in which case they are each edited in turn. Each filename must be a full path, starting at the root directory (starting with '/').</p>
<p>If you want to just view a file, use <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1).</p>
<p>For more complex cases you should look at the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) tool (see &quot;USING GUESTFISH&quot; below).</p>
<p>&quot;virt-edit&quot; cannot be used to create a new file. <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) can do that and much more.</p> <h2>EXAMPLES</h2>
<p>Edit the named files interactively:</p>

<pre> virt-edit -d mydomain /boot/grub/grub.conf
 virt-edit -d mydomain /etc/passwd
</pre>
<p>For Windows guests, some Windows paths are understood:</p>

<pre> virt-edit -d mywindomain 'c:\autoexec.bat'
</pre>
<p>If Perl is installed, you can also edit files non-interactively (see &quot;NON-INTERACTIVE EDITING&quot; below). To change the init default level to 5:</p>

<pre> virt-edit -d mydomain /etc/inittab -e 's/^id:.*/id:5:initdefault:/'
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>-b</b> EXTENSION</dt> 
 
<dt><b>--backup</b> EXTENSION</dt> 
<dd>Create a backup of the original file <i>in the guest disk image</i>. The backup has the original filename with &quot;extension&quot; added. <p>Usually the first character of &quot;extension&quot; would be a dot &quot;.&quot; so you would write:</p>  <pre> virt-edit -b .orig [etc]
    </pre> <p>By default, no backup file is made.</p> </dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly, then libvirt is not used at all.</p> </dd> 
<dt><b>-d</b> GUEST</dt> 
 
<dt><b>--domain</b> GUEST</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-edit normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>-e</b> EXPR</dt> 
 
<dt><b>--edit</b> EXPR</dt> 
 
<dt><b>--expr</b> EXPR</dt> 
<dd>Instead of launching the external editor, non-interactively apply the Perl expression &quot;EXPR&quot; to each line in the file. See &quot;NON-INTERACTIVE EDITING&quot; below. <p>Be careful to properly quote the expression to prevent it from being altered by the shell.</p> <p>Note that this option is only available when Perl 5 is installed.</p> </dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-edit --format=raw -a disk.img file
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-edit --format=raw -a disk.img --format -a another.img file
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
<p>Previous versions of virt-edit allowed you to write either:</p>

<pre> virt-edit disk.img [disk.img ...] file
</pre>
<p>or</p>

<pre> virt-edit guestname file
</pre>
<p>whereas in this version you should use <i>-a</i> or <i>-d</i> respectively to avoid the confusing case where a disk image might have the same name as a guest.</p>
<p>For compatibility the old style is still supported.</p> <h2>NON-INTERACTIVE EDITING</h2>
<p>&quot;virt-edit&quot; normally calls out to $EDITOR (or vi) so the system administrator can interactively edit the file.</p>
<p>There are two ways also to use &quot;virt-edit&quot; from scripts in order to make automated edits to files. (Note that although you <i>can</i> use &quot;virt-edit&quot; like this, it’s less error-prone to write scripts directly using the libguestfs API and Augeas for configuration file editing.)</p>
<p>The first method is to temporarily set $EDITOR to any script or program you want to run. The script is invoked as &quot;$EDITOR tmpfile&quot; and it should update &quot;tmpfile&quot; in place however it likes.</p>
<p>The second method is to use the <i>-e</i> parameter of &quot;virt-edit&quot; to run a short Perl snippet in the style of <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1). For example to replace all instances of &quot;foo&quot; with &quot;bar&quot; in a file:</p>

<pre> virt-edit -d domname filename -e 's/foo/bar/'
</pre>
<p>The full power of Perl regular expressions can be used (see <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)). For example to delete root’s password you could do:</p>

<pre> virt-edit -d domname /etc/passwd -e 's/^root:.*?:/root::/'
</pre>
<p>What really happens is that the snippet is evaluated as a Perl expression for each line of the file. The line, including the final &quot;\n&quot;, is passed in $_ and the expression should update $_ or leave it unchanged.</p>
<p>To delete a line, set $_ to the empty string. For example, to delete the &quot;apache&quot; user account from the password file you can do:</p>

<pre> virt-edit -d mydomain /etc/passwd -e '$_ = &quot;&quot; if /^apache:/'
</pre>
<p>To insert a line, prepend or append it to $_. However appending lines to the end of the file is rather difficult this way since there is no concept of &quot;last line of the file&quot; - your expression just doesn't get called again. You might want to use the first method (setting $EDITOR) if you want to do this.</p>
<p>The variable $lineno contains the current line number. As is traditional, the first line in the file is number 1.</p>
<p>The return value from the expression is ignored, but the expression may call &quot;die&quot; in order to abort the whole program, leaving the original file untouched.</p>
<p>Remember when matching the end of a line that $_ may contain the final &quot;\n&quot;, or (for DOS files) &quot;\r\n&quot;, or if the file does not end with a newline then neither of these. Thus to match or substitute some text at the end of a line, use this regular expression:</p>

<pre> /some text(\r?\n)?$/
</pre>
<p>Alternately, use the perl &quot;chomp&quot; function, being careful not to chomp $_ itself (since that would remove all newlines from the file):</p>

<pre> my $m = $_; chomp $m; $m =~ /some text$/
</pre> <h2>WINDOWS PATHS</h2>
<p>&quot;virt-edit&quot; has a limited ability to understand Windows drive letters and paths (eg. <i>E:\foo\bar.txt</i>).</p>
<p>If and only if the guest is running Windows then:</p>
<ul> <li>Drive letter prefixes like &quot;C:&quot; are resolved against the Windows Registry to the correct filesystem.</li> <li>Any backslash (&quot;\&quot;) characters in the path are replaced with forward slashes so that libguestfs can process it.</li> <li>The path is resolved case insensitively to locate the file that should be edited.</li>
</ul>
<p>There are some known shortcomings:</p>
<ul> <li>Some NTFS symbolic links may not be followed correctly.</li> <li>NTFS junction points that cross filesystems are not followed.</li>
</ul> <h2>USING GUESTFISH</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) is a more powerful, lower level tool which you can use when &quot;virt-edit&quot; doesn't work.</p>
<p>Using &quot;virt-edit&quot; is approximately equivalent to doing:</p>

<pre> guestfish --rw -i -d domname edit /file
</pre>
<p>where &quot;domname&quot; is the name of the libvirt guest, and <i>/file</i> is the full path to the file.</p>
<p>The command above uses libguestfs’s guest inspection feature and so does not work on guests that libguestfs cannot inspect, or on things like arbitrary disk images that don't contain guests. To edit a file on a disk image directly, use:</p>

<pre> guestfish --rw -a disk.img -m /dev/sda1 edit /file
</pre>
<p>where <i>disk.img</i> is the disk image, <i>/dev/sda1</i> is the filesystem within the disk image to edit, and <i>/file</i> is the full path to the file.</p>
<p>&quot;virt-edit&quot; cannot create new files. Use the guestfish commands &quot;touch&quot;, &quot;write&quot; or &quot;upload&quot; instead:</p>

<pre> guestfish --rw -i -d domname touch /newfile
 guestfish --rw -i -d domname write /newfile &quot;new content&quot;
 guestfish --rw -i -d domname upload localfile /newfile
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;EDITOR&quot;</dt> 
<dd>If set, this string is used as the editor. It may contain arguments, eg. &quot;emacs -nw&quot; <p>If not set, &quot;vi&quot; is used.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-in/">virt-copy-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), http://libguestfs.org/, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1).</p> <h2>AUTHOR</h2>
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
