---

title: "virt-rescue(1)"
name: "virt-rescue"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-rescue/"
description: "virt-rescue – Run a rescue shell on a virtual machine"
---

<p>virt-rescue – Run a rescue shell on a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-rescue [--options] -d domname
 virt-rescue [--options] -a disk.img [-a disk.img ...] [-i]</code></pre><p>Old style:</p><pre><code> virt-rescue [--options] domname
 virt-rescue [--options] disk.img [disk.img ...]</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-rescue&quot; in write mode on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p>
<p>Use the <i>--ro</i> (read-only) option to use &quot;virt-rescue&quot; safely if the disk image or virtual machine might be live. You may see strange or inconsistent results if running concurrently with other changes, but with this option you won't risk disk corruption.</p> <h2>DESCRIPTION</h2>
<p>virt-rescue is like a Rescue CD, but for virtual machines, and without the need for a CD. virt-rescue gives you a rescue shell and some simple recovery tools which you can use to examine or rescue a virtual machine or disk image.</p>
<p>You can run virt-rescue on any virtual machine known to libvirt, or directly on disk image(s):</p>

<pre> virt-rescue -d GuestName -i
 virt-rescue --ro -a /path/to/disk.img -i
 virt-rescue -a /dev/sdc
</pre>
<p>For live VMs you <i>must</i> use the <i>--ro</i> option.</p>
<p>When you run virt-rescue on a virtual machine or disk image, you are placed in an interactive bash shell where you can use many ordinary Linux commands. What you see in <i>/</i> (<i>/bin</i>, <i>/lib</i> etc) is the rescue appliance. You must mount the virtual machine’s filesystems. There is an empty directory called <i>/sysroot</i> where you can mount filesystems.</p>
<p>To automatically mount the virtual machine’s filesystems under <i>/sysroot</i> use the <i>-i</i> option. This uses libguestfs inspection to find the filesystems and mount them in the right place. You can also mount filesystems individually using the <i>-m</i> option.</p>
<p>Another way is to list the logical volumes (with <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8)) and partitions (with <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8)) and mount them by hand:</p>

<pre> &gt;&lt;rescue&gt; lvs
 LV      VG        Attr   LSize   Origin Snap%  Move Log Copy%  Convert
 lv_root vg_f15x32 -wi-a-   8.83G
 lv_swap vg_f15x32 -wi-a- 992.00M
 &gt;&lt;rescue&gt; mount /dev/vg_f15x32/lv_root /sysroot
 &gt;&lt;rescue&gt; mount /dev/vda1 /sysroot/boot
 &gt;&lt;rescue&gt; ls /sysroot
</pre>
<p>Another command to list available filesystems is <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1).</p>
<p>To run commands in a Linux guest (for example, grub), you should chroot into the /sysroot directory first:</p>

<pre> &gt;&lt;rescue&gt; chroot /sysroot
</pre> <h3>NOTES</h3>
<p>Virt-rescue can be used on <i>any</i> disk image file or device, not just a virtual machine. For example you can use it on a blank file if you want to partition that file (although we would recommend using <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) instead as it is more suitable for this purpose). You can even use virt-rescue on things like USB drives, SD cards and hard disks.</p>
<p>You can get virt-rescue to give you scratch disk(s) to play with. This is useful for testing out Linux utilities (see <i>--scratch</i>).</p>
<p>Virt-rescue does not require root. You only need to run it as root if you need root to open the disk image.</p>
<p>This tool is just designed for quick interactive hacking on a virtual machine. For more structured access to a virtual machine disk image, you should use <b>guestfs</b>(3). To get a structured shell that you can use to make scripted changes to guests, use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> FILE</dt> 
 
<dt><b>--add</b> FILE</dt> 
<dd>Add &quot;FILE&quot; which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--append</b> KERNELOPTS</dt> 
<dd>Pass additional options to the rescue kernel.</dd> 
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
<dt><b>-e none</b></dt> 
<dd>Disable the escape key.</dd> 
<dt><b>-e</b> KEY</dt> 
<dd>Set the escape key to the given key sequence. The default is &quot;^]&quot;. To specify the escape key you can use:</dd>
</dl> <dl> 
<dt>&quot;^x&quot;</dt> 
<dd>Control key + &quot;x&quot; key.</dd> 
<dt>&quot;none&quot;</dt> 
<dd><i>-e none</i> means there is no escape key, escapes are disabled.</dd>
</dl> <p>See &quot;ESCAPE KEY&quot; below for further information.</p> <dl> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-rescue --format=raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-rescue --format=raw -a disk.img --format -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--inspector</b></dt> 
<dd>Using <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) code, inspect the disks looking for an operating system and mount filesystems as they would be mounted on the real virtual machine. <p>The filesystems are mounted on <i>/sysroot</i> in the rescue environment.</p> </dd> 
<dt><b>--memsize</b> MB</dt> 
<dd>Change the amount of memory allocated to the rescue system. The default is set by libguestfs and is small but adequate for running system tools. The occasional program might need more memory. The parameter is specified in megabytes.</dd> 
<dt><b>-m</b> dev[:mountpoint[:options[:fstype]]]</dt> 
 
<dt><b>--mount</b> dev[:mountpoint[:options[:fstype]]]</dt> 
<dd>Mount the named partition or logical volume on the given mountpoint <b>in the guest</b> (this has nothing to do with mountpoints in the host). <p>If the mountpoint is omitted, it defaults to <i>/</i>. You have to mount something on <i>/</i>.</p> <p>The filesystems are mounted under <i>/sysroot</i> in the rescue environment.</p> <p>The third (and rarely used) part of the mount parameter is the list of mount options used to mount the underlying filesystem. If this is not given, then the mount options are either the empty string or &quot;ro&quot; (the latter if the <i>--ro</i> flag is used). By specifying the mount options, you override this default choice. Probably the only time you would use this is to enable ACLs and/or extended attributes if the filesystem can support them:</p>  <pre> -m /dev/sda1:/:acl,user_xattr
    </pre> <p>The fourth part of the parameter is the filesystem driver to use, such as &quot;ext3&quot; or &quot;ntfs&quot;. This is rarely needed, but can be useful if multiple drivers are valid for a filesystem (eg: &quot;ext2&quot; and &quot;ext3&quot;), or if libguestfs misidentifies a filesystem.</p> </dd> 
<dt><b>--network</b></dt> 
<dd>Enable QEMU user networking in the guest. See &quot;NETWORK&quot;.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--ro</b></dt> 
<dd>Open the image read-only. <p>The option must always be used if the disk image or virtual machine might be running, and is generally recommended in cases where you don't need write access to the disk.</p> <p>See also &quot;OPENING DISKS FOR READ AND WRITE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> </dd> 
<dt><b>--scratch</b></dt> 
 
<dt><b>--scratch=N</b></dt> 
<dd>The <i>--scratch</i> option adds a large scratch disk to the rescue appliance. <i>--scratch=N</i> adds &quot;N&quot; scratch disks. The scratch disk(s) are deleted automatically when virt-rescue exits. <p>You can also mix <i>-a</i>, <i>-d</i> and <i>--scratch</i> options. The scratch disk(s) are added to the appliance in the order they appear on the command line.</p> </dd> 
<dt><b>--selinux</b></dt> 
<dd>This option is provided for backwards compatibility and does nothing.</dd> 
<dt><b>--smp</b> N</dt> 
<dd>Enable N ≥ 2 virtual CPUs in the rescue appliance.</dd> 
<dt><b>--suggest</b></dt> 
<dd>This option was used in older versions of virt-rescue to suggest what commands you could use to mount filesystems under <i>/sysroot</i>. For the current version of virt-rescue, it is easier to use the <i>-i</i> option instead. <p>This option implies <i>--ro</i> and is safe to use even if the guest is up or if another virt-rescue is running.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-w</b></dt> 
 
<dt><b>--rw</b></dt> 
<dd>This changes the <i>-a</i>, <i>-d</i> and <i>-m</i> options so that disks are added and mounts are done read-write. <p>See &quot;OPENING DISKS FOR READ AND WRITE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> </dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>OLD-STYLE COMMAND LINE ARGUMENTS</h2>
<p>Previous versions of virt-rescue allowed you to write either:</p>

<pre> virt-rescue disk.img [disk.img ...]
</pre>
<p>or</p>

<pre> virt-rescue guestname
</pre>
<p>whereas in this version you should use <i>-a</i> or <i>-d</i> respectively to avoid the confusing case where a disk image might have the same name as a guest.</p>
<p>For compatibility the old style is still supported.</p> <h2>NETWORK</h2>
<p>Adding the <i>--network</i> option enables QEMU user networking in the rescue appliance. There are some differences between user networking and ordinary networking:</p>
<dl> 
<dt>ping does not work</dt> 
<dd>Because the ICMP ECHO_REQUEST protocol generally requires root in order to send the ping packets, and because virt-rescue must be able to run as non-root, QEMU user networking is not able to emulate the <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8) command. The ping command will appear to resolve addresses but will not be able to send or receive any packets. This does not mean that the network is not working.</dd> 
<dt>cannot receive connections</dt> 
<dd>QEMU user networking cannot receive incoming connections.</dd> 
<dt>making TCP connections</dt> 
<dd>The virt-rescue appliance needs to be small and so does not include many network tools. In particular there is no <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) command. You can make TCP connections from the shell using the magical <i>/dev/tcp/&lt;hostname&gt;/&lt;port&gt;</i> syntax:  <pre> exec 3&lt;&gt;/dev/tcp/redhat.com/80
 echo &quot;GET /&quot; &gt;&amp;3
 cat &lt;&amp;3
    </pre> <p>See <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) for more details.</p> </dd>
</dl> <h2>ESCAPE KEY</h2>
<p>Virt-rescue supports various keyboard escape sequences which are entered by pressing &quot;^]&quot; (Control key + &quot;]&quot; key).</p>
<p>You can change the escape key using the <i>-e</i> option on the command line (see above), and you can disable escapes completely using <i>-e none</i>. The rest of this section assumes the default escape key.</p>
<p>The following escapes can be used:</p>
<dl> 
<dt>&quot;^] ?&quot;</dt> 
 
<dt>&quot;^] h&quot;</dt> 
<dd>Prints a brief help text about escape sequences.</dd> 
<dt>&quot;^] i&quot;</dt> 
<dd>Prints brief libguestfs inspection information for the guest. This only works if you used <i>-i</i> on the virt-rescue command line.</dd> 
<dt>&quot;^] q&quot;</dt> 
 
<dt>&quot;^] x&quot;</dt> 
<dd>Quits virt-rescue immediately.</dd> 
<dt>&quot;^] s&quot;</dt> 
<dd>Synchronize the filesystems (sync).</dd> 
<dt>&quot;^] u&quot;</dt> 
<dd>Unmounts all the filesystems, except for the root (appliance) filesystems.</dd> 
<dt>&quot;^] z&quot;</dt> 
<dd>Suspend virt-rescue (like pressing &quot;^Z&quot; except that it affects virt-rescue rather than the program inside the rescue shell).</dd> 
<dt>&quot;^] ^]&quot;</dt> 
<dd>Sends the literal character &quot;^]&quot; (ASCII 0x1d) through to the rescue shell.</dd>
</dl> <h2>CAPTURING CORE DUMPS</h2>
<p>If you are testing a tool inside virt-rescue and the tool (<b>not</b> virt-rescue) segfaults, it can be tricky to capture the core dump outside virt-rescue for later analysis. This section describes one way to do this.</p>
<dl> 
<dt>1.</dt> 
<dd>Create a scratch disk for core dumps:  <pre> truncate -s 4G /tmp/corefiles
 virt-format --partition=mbr --filesystem=ext2 -a /tmp/corefiles
 virt-filesystems -a /tmp/corefiles --all --long -h
    </pre> </dd> 
<dt>2.</dt> 
<dd>When starting virt-rescue, attach the core files disk last:  <pre> virt-rescue --rw [-a ...] -a /tmp/corefiles
    </pre> <p><b>NB.</b> If you use the <i>--ro</i> option, then virt-rescue will silently not write any core files to <i>/tmp/corefiles</i>.</p> </dd> 
<dt>3.</dt> 
<dd>Inside virt-rescue, mount the core files disk. Note replace <i>/dev/sdb1</i> with the last disk index. For example if the core files disk is the last of four disks, you would use <i>/dev/sdd1</i>.  <pre> &gt;&lt;rescue&gt; mkdir /tmp/mnt
 &gt;&lt;rescue&gt; mount /dev/sdb1 /tmp/mnt
    </pre> </dd> 
<dt>4.</dt> 
<dd>Enable core dumps in the rescue kernel:  <pre> &gt;&lt;rescue&gt; echo '/tmp/mnt/core.%p' &gt; /proc/sys/kernel/core_pattern
 &gt;&lt;rescue&gt; ulimit -Hc unlimited
 &gt;&lt;rescue&gt; ulimit -Sc unlimited
    </pre> </dd> 
<dt>5.</dt> 
<dd>Run the tool that caused the core dump. The core dump will be written to <i>/tmp/mnt/core.PID</i>.  <pre> &gt;&lt;rescue&gt; ls -l /tmp/mnt
 total 1628
 -rw------- 1 root root 1941504 Dec  7 13:13 core.130
 drwx------ 2 root root   16384 Dec  7 13:00 lost+found
    </pre> </dd> 
<dt>6.</dt> 
<dd>Before exiting virt-rescue, unmount (or at least sync) the disks:  <pre> &gt;&lt;rescue&gt; umount /tmp/mnt
 &gt;&lt;rescue&gt; exit
    </pre> </dd> 
<dt>7.</dt> 
<dd>Outside virt-rescue, the core dump(s) can be removed from the disk using <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1). For example:  <pre> guestfish --ro -a /tmp/corefiles -m /dev/sda1
 &gt;&lt;fs&gt; ll /
 &gt;&lt;fs&gt; download /core.NNN /tmp/core.NNN
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Several environment variables affect virt-rescue. See &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3) for the complete list.</p> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/libguestfs/libguestfs-tools.conf</dt> 
 
<dt>$HOME/.libguestfs-tools.rc</dt> 
 
<dt>$XDG_CONFIG_DIRS/libguestfs/libguestfs-tools.conf</dt> 
 
<dt>/etc/libguestfs-tools.conf</dt> 
<dd>This configuration file controls the default read-only or read-write mode (<i>--ro</i> or <i>--rw</i>). <p>See <b><a href="/docs/linux/man/5-libguestfs-tools-conf/">libguestfs-tools.conf</a></b>(5).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/5-libguestfs-tools-conf/">libguestfs-tools.conf</a></b>(5), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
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
