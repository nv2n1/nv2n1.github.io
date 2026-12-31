---

title: "guestfs-testing(1)"
name: "guestfs-testing"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-testing/"
description: "guestfs-testing – manual testing of libguestfs, you can help!"
---

<p>guestfs-testing – manual testing of libguestfs, you can help!</p> <h2>DESCRIPTION</h2>
<p>This page has manual tests you can try on libguestfs. Everyone has a slightly different combination of platform, hardware and guests, so this testing is very valuable. Thanks for helping out!</p>
<p>Tests marked with a <b>*</b> (asterisk) can <b>destroy data</b> if you're not careful. The others are safe and won't modify anything.</p>
<p>These tests <b>require libguestfs ≥ 1.22</b>.</p>
<p>You can report bugs you find through this link:</p>
<p>https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>or post on the mailing list (registration is <b>not</b> required, but if you're not registered then you'll have to wait for a moderator to manually approve your message):</p>
<p>https://lists.libguestfs.org</p> <h2>TESTS</h2> <h3>Run libguestfs-test-tool</h3>
<p>Run:</p>

<pre> libguestfs-test-tool
</pre>
<p>This command does a very simple, non-destructive test that basic libguestfs is functioning. You don't need to run it as root.</p>
<p>If it <i>doesn't</i> print &quot;===== TEST FINISHED OK =====&quot;, report it as a bug. It is very important that you include the <b>complete, unedited</b> output of &quot;libguestfs-test-tool&quot; in your bug report. See the &quot;BUGS&quot; section at the end of this page.</p> <h3>Check KVM acceleration is being used.</h3>
<p>If your host has hardware virt acceleration, then with a hot cache libguestfs should be able to start up in a few seconds. Run the following command a few times:</p>

<pre> time guestfish -a /dev/null run
</pre>
<p>After a few runs, the time should settle down to a few seconds (under 3 seconds on fast 64 bit hardware).</p>
<p>If the command above does not work at all, use <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1).</p> <h3>Check which version of libguestfs, qemu, libvirt, etc is being used.</h3>
<p>Look at the output of &quot;libguestfs-test-tool&quot; and check:</p>
<ul> <li>Which version of libguestfs is being used? Near the beginning of the output you'll see a line like:  <pre> library version: 1.22.0fedora=19,release=1.fc19,libvirt
    </pre> </li> <li>Is libvirt being used? You can tell the difference by looking for the backend:  <pre> guestfs_get_backend: direct
    </pre> <p>or:</p>  <pre> guestfs_get_backend: libvirt
    </pre> </li> <li>Which version of qemu is being used? It may be printed out:  <pre> libguestfs: qemu version 1.5
    </pre> </li> <li>Which kernel is being used? <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1) will try to pick the latest kernel installed on your machine. You can see the version in the appliance output, eg:  <pre> [    0.000000] Linux version 3.9.2-200.fc18.x86_64 [...]
    </pre> </li>
</ul> <h3>Try to open a local guest image with guestfish.</h3>
<p>You can use any guest disk image for this test. Make sure you use the &quot;--ro&quot; flag so that <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) will open the disk image read-only.</p>

<pre> guestfish --ro -a /path/to/disk.img -i
</pre>
<p>If the command is successful, it should print out the guest operating system name and put you at the guestfish &quot;&gt;&lt;fs&gt;&quot; prompt. You can use guestfish commands like &quot;ll /&quot; to look inside the disk image. To exit, type &quot;exit&quot;.</p>
<p>If you get an error, try enabling debugging (add &quot;-v&quot; to the command line). Also make sure that <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) succeeds.</p> <h3>Try to open a remote guest image with guestfish.</h3>
<p>You may also have to disable libvirt by setting this:</p>

<pre> export LIBGUESTFS_BACKEND=direct
</pre>
<p>If you have a disk image available over HTTP/FTP, try to open it.</p>

<pre> guestfish --ro -i --format=raw -a http://www.example.com/disk.img
</pre>
<p>For SSH you will need to make sure that ssh-agent is set up so you don't need a password to log in to the remote machine. Then a command similar to this should work:</p>

<pre> guestfish --ro -i --format=raw \
   -a ssh://remote.example.com/path/to/disk.img
</pre>
<p>If you get an error, try enabling debugging (add &quot;-v&quot; to the command line). Also make sure that <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) succeeds.</p> <h3>Run virt-alignment-scan on all your guests.</h3>
<p>Run <b><a href="/docs/linux/man/1-virt-alignment-scan/">virt-alignment-scan</a></b>(1) on guests or disk images:</p>

<pre> virt-alignment-scan -a /path/to/disk.img
</pre>
<p>or:</p>

<pre> virt-alignment-scan -d Guest
</pre>
<p>Does the alignment report match how the guest partitions are aligned?</p> <h3>Run virt-cat on some files in guests.</h3>
<p><b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1) can display files from guests. For a Linux guest, try:</p>

<pre> virt-cat LinuxGuest /etc/passwd
</pre>
<p>A recent feature is support for Windows paths, for example:</p>

<pre> virt-cat WindowsGuest 'c:\windows\win.ini'
</pre>
<p>An even better test is if you have a Windows guest with multiple drives. Do &quot;D:&quot;, &quot;E:&quot; etc paths work correctly?</p> <h3><b>*</b> Copy some files into a <b>shut off</b> guest.</h3>
<p><b><a href="/docs/linux/man/1-virt-copy-in/">virt-copy-in</a></b>(1) can recursively copy files and directories into a guest or disk image.</p>

<pre> virt-copy-in -d Guest /etc /tmp
</pre>
<p>This should copy local directory <i>/etc</i> to <i>/tmp/etc</i> in the guest (recursively). If you boot the guest, can you see all of the copied files and directories?</p>
<p>Shut the guest down and try copying multiple files and directories:</p>

<pre> virt-copy-in -d Guest /home /etc/issue /tmp
</pre> <h3>Copy some files out of a guest.</h3>
<p><b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1) can recursively copy files and directories out of a guest or disk image.</p>

<pre> virt-copy-out -d Guest /home .
</pre>
<p>Note the final space and period in the command is not a typo.</p>
<p>This should copy <i>/home</i> from the guest into the current directory.</p> <h3>Run virt-df.</h3>
<p><b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1) lists disk space. Run:</p>

<pre> virt-df
</pre>
<p>You can try comparing this to the results from <b><a href="/docs/linux/man/1-df/">df</a></b>(1) inside the guest, but there are some provisos:</p>
<ul> <li>The guest must be idle.</li> <li>The guest disks must be synched using <b><a href="/docs/linux/man/1-sync/">sync</a></b>(1).</li> <li>Any action such as booting the guest will write log files causing the numbers to change.</li>
</ul>
<p>We don’t guarantee that the numbers will be identical even under these circumstances. They should be similar. It would indicate a bug if you saw greatly differing numbers.</p> <h3>Try importing virt-df CSV output into a spreadsheet or database.</h3>
<p>Run:</p>

<pre> virt-df --csv &gt; /tmp/report.csv
</pre>
<p>Now try to load this into your favorite spreadsheet or database. Are the results reproduced faithfully in the spreadsheet/database?</p>
<p>http://www.postgresql.org/docs/8.1/static/sql-copy.html http://dev.mysql.com/doc/refman/5.1/en/load-data.html</p> <h3><b>*</b> Edit a file in a <b>shut off</b> guest.</h3>
<p><b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1) can edit files in guests. Try this command on a RHEL or Fedora guest:</p>

<pre> virt-edit LinuxGuest /etc/sysconfig/network
</pre>
<p>On other Linux guests try editing other files such as:</p>

<pre> virt-edit LinuxGuest /etc/motd
</pre>
<p>Are the changes seen inside the guest when it is booted?</p> <h3>Display the filesystems / partitions / LVs in a guest.</h3>
<p><b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) can be used to display filesystems in a guest. Try this command on any disk image or guest:</p>

<pre> virt-filesystems -a /path/to/disk.img --all --long -h
</pre>
<p>or:</p>

<pre> virt-filesystems -d Guest --all --long -h
</pre>
<p>Do the results match what is seen in the guest?</p> <h3>Run virt-inspector on all your guests.</h3>
<p>Use <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) to get a report on all of your guests or disk images:</p>

<pre> virt-inspector -a /path/to/disk.img | less
</pre>
<p>or:</p>

<pre> virt-inspector -d Guest | less
</pre>
<p>Do the results match what is actually in the guest?</p>
<p>If you have an unusual guest (a rare Linux distro, a very new version of Windows), does virt-inspector recognize it? If not, then it's probably a bug.</p> <h3>Try the auditing features of virt-ls on all your guests.</h3>
<p>List all setuid or setgid programs in a Linux virtual machine:</p>

<pre> virt-ls -lR -d Guest / | grep '^- [42]'
</pre>
<p>List all public-writable directories in a Linux virtual machine:</p>

<pre> virt-ls -lR -d Guest / | grep '^d ...7'
</pre>
<p>List all Unix domain sockets in a Linux virtual machine:</p>

<pre> virt-ls -lR -d Guest / | grep '^s'
</pre>
<p>List all regular files with filenames ending in ‘.png’:</p>

<pre> virt-ls -lR -d Guest / | grep -i '^-.*\.png$'
</pre>
<p>Display files larger than 10MB in home directories:</p>

<pre> virt-ls -lR -d Guest /home | awk '$3 &gt; 10*1024*1024'
</pre>
<p>Find everything modified in the last 7 days:</p>

<pre> virt-ls -lR -d Guest --time-days / | awk '$6 &lt;= 7'
</pre>
<p>Find regular files modified in the last 24 hours:</p>

<pre> virt-ls -lR -d Guest --time-days / | grep '^-' | awk '$6 &lt; 1'
</pre>
<p>Do the results match what is in the guest?</p> <h3>Create a disk image from a tarball.</h3>
<p>Use <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1) to create a disk image from any tarball that you happen to have:</p>

<pre> virt-make-fs --partition=mbr --type=vfat /any/tarball.tar.gz output.img
</pre>
<p>Add ‘output.img’ as a raw disk to an existing guest. Check the guest can see the files. This test is particularly useful if you try it with a Windows guest.</p>
<p>Try other partitioning schemes, eg. <i>--partition=gpt</i>.</p>
<p>Try other filesystem formats, eg. <i>--type=ntfs</i>, <i>--type=ext2</i>.</p> <h3><b>*</b> Run virt-rescue on a <b>shut off</b> disk image or guest.</h3>
<p>Use <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) to examine, rescue or repair a <b>shut off</b> guest or disk image:</p>

<pre> virt-rescue -a /path/to/disk.img
</pre>
<p>or:</p>

<pre> virt-rescue -d Guest
</pre>
<p>Can you use ordinary shell commands to examine the guest?</p> <h3><b>*</b> Resize your guests.</h3>
<p>Use <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1) to give a guest some more disk space. For example, if you have a disk image that is smaller than 30G, increase it to 30G by doing:</p>

<pre> truncate -s 30G newdisk.img
 virt-filesystems -a /path/to/olddisk.img --all --long -h
 virt-resize /path/to/olddisk.img newdisk.img --expand /dev/sda1
 qemu-kvm -m 1024 -hda newdisk.img
</pre>
<p>Does the guest still boot? Try expanding other partitions.</p> <h3><b>*</b> Sparsify a guest disk.</h3>
<p>Using <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1), make a disk image more sparse:</p>

<pre> virt-sparsify /path/to/olddisk.img newdisk.img
</pre>
<p>Is <i>newdisk.img</i> still bootable after sparsifying? Is the resulting disk image smaller (use &quot;du&quot; to check)?</p> <h3>Build and boot a guest</h3>
<p>Using <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), choose a guest from the list:</p>

<pre> virt-builder -l
</pre>
<p>build it:</p>

<pre> virt-builder -o disk.img [os-version from list above]
</pre>
<p>and boot it:</p>

<pre> qemu-kvm -cpu host -m 2048 -drive file=disk.img,format=raw
</pre>
<p>Does it boot?</p> <h3><b>*</b> &quot;Sysprep&quot; a <b>shut off</b> Linux guest.</h3>
<p><b>Note</b> that this really will mess up an existing guest, so it's better to clone the guest before trying this.</p>

<pre> virt-sysprep --hostname newhost.example.com -a /path/to/disk.img
</pre>
<p>Was the sysprep successful? After booting, what changes were made and were they successful?</p> <h3>Dump the Windows Registry from your Windows guests.</h3>
<p>Use <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1) to dump out the Windows Registry from any Windows guests that you have.</p>

<pre> virt-win-reg --unsafe-printable-strings WindowsGuest 'HKLM\Software' |
   less
 virt-win-reg --unsafe-printable-strings WindowsGuest 'HKLM\System' |
   less
</pre>
<p>Does the output match running &quot;regedit&quot; inside the guest?</p>
<p>A recent feature is the ability to dump user registries, so try this, replacing <i>username</i> with the name of a local user in the guest:</p>

<pre> virt-win-reg --unsafe-printable-strings WindowsGuest 'HKEY_USERS\username' |
   less
</pre> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b>guestfs-examples</b>(3), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
