---

title: "guestfs-recipes(1)"
name: "guestfs-recipes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-recipes/"
description: "guestfs-recipes – libguestfs, guestfish and virt tools recipes"
---

<p>guestfs-recipes – libguestfs, guestfish and virt tools recipes</p> <h2>DESCRIPTION</h2>
<p>This page contains recipes for and links to things you can do using libguestfs, <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) and the virt tools.</p> <h2>Access a remote disk image using guestfish</h2>
<p>If the disk image is on a remote server which is accessible using SSH, HTTP, FTP, NBD, iSCSI, or similar, then you can open it directly. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) for several examples. This requires libguestfs ≥ 1.22 and qemu ≥ 1.5.</p> <h2>Audit a virtual machine for setuid files</h2>
<p>See: &quot;EXAMPLES&quot; in <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1).</p> <h2>Audit a virtual machine for vulnerabilities and security problems</h2>
<p>See: https://rwmj.wordpress.com/2013/05/16/scanning-offline-guests-using-openscap-and-guestmount/#content</p> <h2>Change the background image in a Windows XP VM</h2>
<p>The links below explain how to use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to change the background image for a user of a Windows XP VM. Unfortunately the technique appears to be substantially different for each version of Windows.</p>
<p>https://lists.fedoraproject.org/pipermail/virt/2011-May/002655.html https://lists.fedoraproject.org/pipermail/virt/2011-May/002658.html</p> <h2>Checksum a file or device within a disk image</h2>
<p>To checksum a whole device, or a partition, LV etc within a disk image:</p>

<pre> guestfish --ro -a disk.img run : checksum-device md5 /dev/sda1
</pre>
<p>Replace &quot;md5&quot; with the type of checksum you want. See &quot;guestfs_checksum_device&quot; in <b>guestfs</b>(3) for a list of supported types.</p>
<p><i>/dev/sda1</i> means &quot;the first partition&quot;. You could use <i>/dev/sda</i> to checksum the whole disk image, or the name of a logical volume or RAID device.</p>
<p>To checksum a single file:</p>

<pre> guestfish --ro -a disk.img -i checksum sha256 /etc/passwd
</pre>
<p>or for a Windows guest:</p>

<pre> guestfish --ro -a disk.img -i \
   checksum sha256 'win:\windows\system32\config\SOFTWARE'
</pre> <h2>Cloning a virtual machine</h2>
<p>Use a combination of tools like <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1), <b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), and virt tools like <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1), <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1) and <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1).</p> <h2>Convert a CD-ROM / DVD / ISO to a tarball</h2>
<p>This converts input <i>cd.iso</i> to output <i>cd.tar.gz</i>:</p>

<pre> guestfish --ro -a cd.iso -m /dev/sda tgz-out / cd.tar.gz
</pre>
<p>To export just a subdirectory, eg. <i>/files</i>, do:</p>

<pre> guestfish --ro -a cd.iso -m /dev/sda tgz-out /files cd.tar.gz
</pre> <h2>Convert from one format/filesystem to another</h2>
<p>If you have a data disk in one format / filesystem / partition / volume manager, you can convert it another using this technique.</p>
<p>In this example, we start with a data disk that has a single partition containing a filesystem, and we want to create another disk that contains the same files but on an ext3 filesystem embedded in a logical volume on a sparse raw-format disk.</p>
<p>First create the formatted-but-empty target disk:</p>

<pre> truncate -s 10G target.img
 virt-format -a target.img --partition=mbr --lvm --filesystem=ext3
</pre>
<p>Now, pipe two guestfish instances together to transfer the old data to the new disk:</p>

<pre> guestfish --ro -a source.img -m /dev/sda1  -- tar-out / - | \
 guestfish --rw -a target.img -m /dev/VG/LV -- tar-in - /
</pre>
<p>To browse the final disk image, do:</p>

<pre> guestfish --ro -a target.img -m /dev/VG/LV
 &gt;&lt;fs&gt; ll /
</pre>
<p>This technique is quite powerful, allowing you for example to split up source directories over the target filesystems.</p>
<p>Note this won’t work (at least, not directly) for bootable virtual machine disks because it doesn't copy over the boot loader.</p> <h2>Convert Windows DVD to bootable USB key</h2>
<p>http://rwmj.wordpress.com/2013/05/09/tip-convert-a-windows-dvd-iso-to-a-bootable-usb-key-using-guestfish/#content</p> <h2>Convert Xen-style partitionless image to partitioned disk image</h2>
<p>Xen disk images are often partitionless, meaning that the filesystem starts directly at the beginning of the disk with no partition table. You can in fact use these directly in KVM (provided the guest isn't Windows), but some people like to convert them to regular partitioned disk images, and this is required for Windows guests. Here is how to use guestfish to do this:</p>

<pre> guestfish
 &gt;&lt;fs&gt; add-ro input.img
 &gt;&lt;fs&gt; sparse output.img 10G     # adjust the output size
 &gt;&lt;fs&gt; run
 # Create a partition table on the output disk:
 &gt;&lt;fs&gt; part-init /dev/sdb mbr
 &gt;&lt;fs&gt; part-add /dev/sdb p 2048 -2048
 # Copy the data to the target partition:
 &gt;&lt;fs&gt; copy-device-to-device /dev/sda /dev/sdb1 sparse:true
 # Optionally resize the target filesystem.  Use ntfsresize
 # for Windows guests:
 &gt;&lt;fs&gt; resize2fs /dev/sdb1
</pre>
<p>Such a disk image won’t be directly bootable. You may need to boot it with an external kernel and initramfs (see below). Or you can use the guestfish commands &quot;syslinux&quot; or &quot;extlinux&quot; to install a SYSLINUX bootloader.</p> <h2>Create empty disk images</h2>
<p>The <b><a href="/docs/linux/man/1-virt-format/">virt-format</a></b>(1) tool can do this directly.</p>
<p>Use <b><a href="/docs/linux/man/1-virt-make-fs/">virt-make-fs</a></b>(1) to create a disk image with content. This can also create some standard disk images such as virtual floppy devices (VFDs).</p>
<p>You can also use the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) <i>-N</i> option to create empty disk images. The useful guide below explains the options available.</p>
<p>https://rwmj.wordpress.com/2010/09/08/new-guestfish-n-options-in-1-5-9/#content</p>
<p><b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) can create minimal guests.</p> <h2>Delete a file (or other simple file operations)</h2>
<p>Use guestfish. To delete a file:</p>

<pre> guestfish -a disk.img -i rm /file/to/delete
</pre>
<p>To touch a file (bring it up to date or create it):</p>

<pre> guestfish -a disk.img -i touch /file/to/touch
</pre>
<p>To stat a file. Since this is a read-only operation, we can make it safer by adding the <i>--ro</i> flag.</p>

<pre> guestfish --ro -a disk.img -i stat /file/to/stat
</pre>
<p>There are dozens of these commands. See <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) or the output of &quot;guestfish -h&quot;</p> <h2>Diff two guests; compare a snapshot to the current version</h2>
<p>Since libguestfs ≥ 1.26, use <b><a href="/docs/linux/man/1-virt-diff/">virt-diff</a></b>(1) to look for differences between two guests (for example if they were originally cloned from the same source), or between two snapshots from the same guest. In earlier versions of libguestfs, use <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1).</p> <h2>Disable a systemd service</h2>
<p>The following is the equivalent of &quot;systemctl mask ...&quot;. To disable the &quot;cloud-init&quot; service so it doesn't start at next boot:</p>

<pre> guestfish -a disk.img -i \
     ln-sf /dev/null /etc/systemd/system/cloud-init.service
</pre>
<p>To disable tmp-on-tmpfs:</p>

<pre> guestfish -a disk.img -i \
     ln-sf /dev/null /etc/systemd/system/tmp.mount
</pre>
<p>One problem with the commands above is there is no feedback if you get the name of the service you are trying to mask wrong. But you can use <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1) to list the available systemd services like this:</p>

<pre> virt-ls -a /tmp/fedora-19.img -R /lib/systemd/system
</pre> <h2>Drive letters over FUSE</h2>
<p>You have a Windows guest, and you want to expose the drive letters as FUSE mountpoints (<i>/C/...</i>, <i>/D/...</i> etc). Instead of <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), use this Perl script:</p>

<pre> #!/usr/bin/perl -w
 use strict;
 use Sys::Guestfs;
 $| = 1;
 die &quot;usage: $0 mountpoint disk.img&quot; if @ARGV &lt; 2;
 my $mp = shift @ARGV;
 my $g = new Sys::Guestfs;
 $g-&gt;add_drive_opts ($_) foreach @ARGV;
 $g-&gt;launch;
 my @roots = $g-&gt;inspect_os;
 die &quot;$0: no operating system found&quot; if @roots != 1;
 my $root = $roots[0];
 die &quot;$0: not Windows&quot; if $g-&gt;inspect_get_type ($root) ne &quot;windows&quot;;
 my %map = $g-&gt;inspect_get_drive_mappings ($root);
 foreach (keys %map) {
     $g-&gt;mkmountpoint (&quot;/$_&quot;);
     eval { $g-&gt;mount ($map{$_}, &quot;/$_&quot;) };
     warn &quot;$@ (ignored)\n&quot; if $@;
 }
 $g-&gt;mount_local ($mp);
 print &quot;filesystem ready on $mp\n&quot;;
 $g-&gt;mount_local_run;
 $g-&gt;shutdown;
</pre>
<p>You can use the script like this:</p>

<pre> $ mkdir /tmp/mnt
 $ ./drive-letters.pl /tmp/mnt windows7.img
 filesystem ready on /tmp/mnt
</pre>
<p>In another window:</p>

<pre> $ cd /tmp/mnt
 $ ls
 C  D
 $ cd C
 $ ls
 Documents and Settings
 PerfLogs
 ProgramData
 Program Files
 [etc]
 $ cd ../..
 $ guestunmount /tmp/mnt
</pre> <h2>Dump raw filesystem content from inside a disk image or VM</h2>
<p>You can use the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) &quot;download&quot; command to extract the raw filesystem content from any filesystem in a disk image or a VM (even one which is encrypted or buried inside an LV or RAID device):</p>

<pre> guestfish --ro -a disk.img run : download /dev/sda1 sda1.img
 guestfish --ro -d Guest run : download /dev/vg_guest/lv_root lv.img
</pre>
<p>To download to stdout, replace the filename with a &quot;-&quot; character:</p>

<pre> guestfish --ro -a disk.img run : download /dev/sda1 - | gzip &gt; sda1.gz
</pre>
<p>To list the filesystems in a disk image, use <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1).</p>
<p>See also &quot;Uploading raw filesystem content&quot;.</p> <h2>Edit grub configuration in a VM</h2>
<p>You can use this to:</p>
<ul> <li>Fix a virtual machine that does not boot.</li> <li>Change which kernel is used to boot the VM.</li> <li>Change kernel command line options.</li>
</ul>
<p>Use <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1) to edit the grub configuration:</p>

<pre> virt-edit -d BrokenGuest /boot/grub2/grub.cfg
</pre>
<p>or for general tinkering inside an unbootable VM use <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) like this:</p>

<pre> virt-rescue -d BrokenGuest
</pre> <h2>Export any directory from a VM</h2>
<p>To export <i>/home</i> from a VM into a local directory use <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1):</p>

<pre> virt-copy-out -d Guest /home .
</pre>
<p>Notes:</p>
<ul> <li>The final dot of the command is not a printing error. It means we want to copy out to the current directory.</li> <li>This creates a directory called &quot;home&quot; under the current directory.</li>
</ul>
<p>If the guest is a Windows guest then you can use drive letters and backslashes, but you must prefix the path with &quot;win:&quot; and quote it to protect it from the shell, like this:</p>

<pre> virt-copy-out -d WinGuest 'win:c:\windows\system32\config' .
</pre>
<p>To get the output as a compressed tarball, do:</p>

<pre> virt-tar-out -d Guest /home - | gzip --best &gt; home.tar.gz
</pre>
<p>Although it sounds tempting, this is usually not a reliable way to get a backup from a running guest. See the entry in the FAQ: http://libguestfs.org/FAQ.html#backup</p> <h2>Export external kernel and initramfs (initrd)</h2>
<p>If a Linux guest doesn't have a boot loader or it is broken, then you can usually boot it using an external kernel and initramfs. In this configuration, the hypervisor acts like a bootloader, loading the kernel from the host disk into guest memory and jumping straight into the kernel.</p>
<p>However you may wonder how to get the right kernel corresponding to the disk image you have. Since libguestfs ≥ 1.24 <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1) can get the latest kernel and corresponding initramfs for you:</p>

<pre> mkdir outputdir
 virt-builder --get-kernel disk.img -o outputdir
 ls -lh outputdir
</pre> <h2>Find out which user is using the most space</h2>
<p>This simple script examines a Linux guest to find out which user is using the most space in their home directory:</p>

<pre> #!/bin/sh -
 
 set -e
 
 vm=&quot;$1&quot;
 dir=/home
 
 eval $(guestfish --ro -d &quot;$vm&quot; -i --listen)
 
 for d in $(guestfish --remote ls &quot;$dir&quot;); do
     echo -n &quot;$dir/$d&quot;
     echo -ne '\t'
     guestfish --remote du &quot;$dir/$d&quot;;
 done | sort -nr -k 2
 
 guestfish --remote exit
</pre> <h2>Get DHCP address from a VM</h2>
<p>The link below explains the many different possible techniques for getting the last assigned DHCP address of a virtual machine.</p>
<p>https://rwmj.wordpress.com/2011/03/31/tip-code-for-getting-dhcp-address-from-a-virtual-machine-disk-image/#content</p>
<p>In the libguestfs source examples directory you will find the latest version of the <i>virt-dhcp-address.c</i> program.</p> <h2>Get the operating system product name string</h2>
<p>Save the following script into a file called <i>product-name.sh</i>:</p>

<pre> #!/bin/sh -
 set -e
 eval &quot;$(guestfish --ro -d &quot;$1&quot; --i --listen)&quot;
 root=&quot;$(guestfish --remote inspect-get-roots)&quot;
 guestfish --remote inspect-get-product-name &quot;$root&quot;
 guestfish --remote exit
</pre>
<p>Make the script executable and run it on a named guest:</p>

<pre> $ product-name.sh fedora-40.img
 Fedora Linux 40 (Forty)
</pre>
<p>You can also use an XPath query on the <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) XML using the &quot;xpath&quot; command line tool or from your favourite programming language:</p>

<pre> $ virt-inspector -a fedora-40.img &gt; xml
 $ xpath -e '//product_name' &lt; xml
 Found 1 nodes in stdin:
 -- NODE --
 &lt;product_name&gt;Fedora Linux 40 (Forty)&lt;/product_name&gt;
</pre> <h2>Get the default boot kernel for a Linux VM</h2>
<p>The link below contains a program to print the default boot kernel for a Linux VM.</p>
<p>https://rwmj.wordpress.com/2010/10/30/tip-use-augeas-to-get-the-default-boot-kernel-for-a-vm/#content</p>
<p>It uses Augeas, and the technique is generally applicable for many different tasks, such as:</p>
<ul> <li>listing the user accounts in the guest</li> <li>what repositories is it configured to use</li> <li>what NTP servers does it connect to</li> <li>what were the boot messages last time it booted</li> <li>listing who was logged in recently</li>
</ul>
<p>http://augeas.net/</p> <h2>Hanging guests</h2>
<p>There are various ways to use libguestfs to find out why a guest is hanging or unresponsive:</p>
<dl> 
<dt>1.</dt> 
<dd>Read the log files using virt-cat:  <pre> virt-cat Guest /var/log/messages | less
    </pre> </dd> 
<dt>2.</dt> 
<dd>Read the Windows Event Log (Windows Vista or later only): <p>https://rwmj.wordpress.com/2011/04/17/decoding-the-windows-event-log-using-guestfish/#content</p> </dd> 
<dt>3.</dt> 
<dd>Find out which files were last updated in a guest: <p>https://rwmj.wordpress.com/2012/02/27/using-libguestfs-to-find-out-why-a-windows-guest-was-hanging/#content</p> <p>This might give you a clue as to what program is running.</p> </dd>
</dl> <h2>Hex-dumping sectors from the guest</h2>
<p>Hex-dump the boot partition (Master Boot Record / first sector):</p>

<pre> guestfish --ro -a disk.img run : pread-device /dev/sda 0x200 0 |
   hexdump -C
</pre>
<p>(0x200 = 512 bytes which is the size of traditional PC sectors)</p>
<p>To hexdump the N'th partition, substitute a number for &quot;N&quot; in the following command:</p>

<pre> guestfish --ro -a disk.img \
     run : pread-device /dev/sda 0x200 $((N*0x200)) |
   hexdump -C
</pre> <h2>Hex-editing sectors in the guest</h2>
<p>Hex-edit the boot partition (Master Boot Record / first sector):</p>

<pre> guestfish --rw -a disk.img run : hexedit /dev/sda 0x200
</pre> <h2>Install packages (RPMs, Debian packages) in a guest</h2>
<p>Since libguestfs 1.26, <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) and <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1) have an <i>--install</i> option for installing packages in Linux guests. (Use virt-customize if you have an existing guest, or virt-builder if you want to create a guest from scratch).</p>
<p>For example:</p>

<pre> virt-builder fedora-20 --install emacs
</pre> <h2>Install packages from an alternate repository</h2>
<p>Since libguestfs 1.26, you can use <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), <b><a href="/docs/linux/man/1-virt-customize/">virt-customize</a></b>(1) or <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1) <i>--edit</i> option to edit repository metadata before installing packages</p>
<p>For example this would install packages from the updates-testing repository in Fedora:</p>

<pre> virt-builder fedora-20 \
   --edit '/etc/yum.repos.d/fedora-updates-testing.repo:
             s/enabled=0/enabled=1/' \
   --install emacs
</pre> <h2>Install SYSLINUX bootloader in a guest</h2>
<p>SYSLINUX is a small, easy to configure bootloader for Linux and Windows guests. If your guest is not bootable, you can install the SYSLINUX bootloader using either the guestfish commands &quot;syslinux&quot; (for FAT-based guests) or &quot;extlinux&quot; (for ext2/3/4 and btrfs-based guests).</p>
<p>This guide assumes a Linux guest where <i>/dev/sda1</i> is <i>/boot</i>, <i>/boot/vmlinuz</i> is the guest kernel, and <i>/dev/sda3</i> is the root partition. For a Windows guest you would need a FAT-formatted boot partition and you would need to use the &quot;syslinux&quot; command instead.</p>
<p>Create a <i>syslinux.cfg</i> configuration file. You should check the SYSLINUX documentation at http://www.syslinux.org but it may look something like this:</p>

<pre> DEFAULT linux
 LABEL linux
   SAY Booting the kernel
   KERNEL vmlinuz
   INITRD initrd
   APPEND ro root=/dev/sda3
</pre>
<p>Locate the syslinux master boot record (a file called something like <i>/usr/share/syslinux/mbr.bin</i>).</p>

<pre> guestfish -a disk.img -i
 # Upload the master boot record and configuration file:
 &gt;&lt;fs&gt; upload ..../mbr.bin /boot/mbr.bin
 &gt;&lt;fs&gt; upload ..../syslinux.cfg /boot/syslinux.cfg
 # Put the MBR into the boot sector:
 &gt;&lt;fs&gt; copy-file-to-device /boot/mbr.bin /dev/sda size:440
 # Install syslinux on the first partition:
 &gt;&lt;fs&gt; extlinux /boot
 # Set the first partition as bootable:
 &gt;&lt;fs&gt; part-set-bootable /dev/sda 1 true
</pre>
<p>See also: http://rwmj.wordpress.com/2013/04/04/new-in-libguestfs-use-syslinux-or-extlinux-to-make-bootable-guests/#content</p> <h2>List applications installed in a VM</h2>
<p>Save the following to a file <i>list-apps.sh</i>:</p>

<pre> #!/bin/sh -
 set -e
 eval &quot;$(guestfish --ro -d &quot;$1&quot; --i --listen)&quot;
 root=&quot;$(guestfish --remote inspect-get-roots)&quot;
 guestfish --remote inspect-list-applications &quot;$root&quot;
 guestfish --remote exit
</pre>
<p>Make the file executable and then you can run it on any named virtual machine:</p>

<pre> # list-apps.sh WinGuest
 [0] = {
   app_name: Mozilla Firefox (3.6.12)
   app_display_name: Mozilla Firefox (3.6.12)
   app_epoch: 0
   app_version: 3.6.12 (en-GB)
   app_release:
   app_install_path: C:\Program Files\Mozilla Firefox
   app_trans_path:
   app_publisher: Mozilla
   app_url: http://www.mozilla.com/en-GB/
   app_source_package:
   app_summary:
   app_description: Mozilla Firefox
 }
 [1] = {
   app_name: VLC media player
   app_display_name: VLC media player 1.1.5
   app_epoch: 0
   app_version: 1.1.5
   app_release:
   app_install_path: C:\Program Files\VideoLAN\VLC
   app_trans_path:
   app_publisher: VideoLAN
   app_url: http://www.videolan.org/
   app_source_package:
   app_summary:
   app_description:
 }
</pre>
<p>If you want to run the script on disk images (instead of libvirt virtual machines), change &quot;-d &quot;$1&quot;&quot; to &quot;-a &quot;$1&quot;&quot;. See also <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1).</p> <h2>List files and directories in a VM</h2>
<p>Use <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1).</p> <h2>List services in a Windows VM</h2>
<p>The link below contains a script that can be used to list out the services from a Windows VM, and whether those services run at boot time or are loaded on demand.</p>
<p>https://rwmj.wordpress.com/2010/12/10/tip-list-services-in-a-windows-guest/#content</p> <h2>Make a disk image sparse</h2>
<p>Use <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1).</p> <h2>Monitor disk usage over time</h2>
<p>You can use <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1) to monitor disk usage of your guests over time. The link below contains a guide.</p>
<p>http://web.archive.org/web/20130214073726/http://virt-tools.org/learning/advanced-virt-df/</p> <h2>Reading the Windows Event Log from Windows Vista (or later)</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) plus the tools described in the link below can be used to read out the Windows Event Log from any virtual machine running Windows Vista or a later version.</p>
<p>https://rwmj.wordpress.com/2011/04/17/decoding-the-windows-event-log-using-guestfish/#content</p> <h2>Remove root password (Linux)</h2>
<p>Using the <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1) <i>-e</i> option you can do simple replacements on files. One use is to remove the root password from a Linux guest:</p>

<pre> virt-edit -d domname /etc/passwd -e 's/^root:.*?:/root::/'
 virt-edit -a disk.img /etc/passwd -e 's/^root:.*?:/root::/'
</pre> <h2>Remove Administrator password (Windows)</h2>
<p>The link below contains one technique for removing the Administrator password from a Windows VM, or to be more precise, it gives you a command prompt the next time you log in which you can use to bypass any security:</p>
<p>https://mdbooth.wordpress.com/2010/10/18/resetting-a-windows-guests-administrator-password-with-guestfish/</p> <h2>Sysprepping a virtual machine (Windows)</h2>
<p>It is possible to do a &quot;sysprep&quot; using libguestfs alone, although not straightforward. Currently there is code in the Aeolus Oz project which does this (using libguestfs). It is likely we will add this to <b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a></b>(1) in future.</p>
<p>https://github.com/clalancette/oz https://www.redhat.com/archives/virt-tools-list/2011-May/msg00019.html</p> <h2>Unpack a live CD</h2>
<p>Linux live CDs often contain multiple layers of disk images wrapped like a Russian doll. You can use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to look inside these multiple layers, as outlined in the guide below.</p>
<p>https://rwmj.wordpress.com/2009/07/15/unpack-the-russian-doll-of-a-f11-live-cd/#content</p> <h2>Uploading and downloading files</h2>
<p>The link below contains general tips on uploading (copying in) and downloading (copying out) files from VMs.</p>
<p>https://rwmj.wordpress.com/2010/12/02/tip-uploading-and-downloading/#content</p> <h2>Uploading raw filesystem content</h2>
<p>You can use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to upload whole filesystems into a VM, even into a filesystem which is encrypted or buried inside an LV or RAID device:</p>

<pre> guestfish --rw -a disk.img run : upload sda1.img /dev/sda1
 guestfish --rw -d Guest run : upload lv.img /dev/vg_guest/lv_root
</pre>
<p>One common problem is that the filesystem isn't the right size for the target. If it is too large, there’s not much you can do with libguestfs - you have to prepare the filesystem differently. But if the filesystem needs to expand into the target, you can use guestfish to resize it to the right size:</p>

<pre> guestfish --rw -d Guest run : \
   upload lv.img /dev/vg_guest/lv_root : \
   resize2fs /dev/vg_guest/lv_root
</pre>
<p>(or use &quot;ntfsresize&quot; if the filesystem is NTFS).</p> <h2>Use libguestfs tools on VMware ESX guests</h2>
<p>The link below explains how to use libguestfs, <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) and the virt tools on any VMware ESX guests, by first sharing the VMware VMFS over sshfs.</p>
<p>https://rwmj.wordpress.com/2011/05/10/tip-use-libguestfs-on-vmware-esx-guests/#content</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b>guestfs-examples</b>(3), <b>guestfs-erlang</b>(3), <b>guestfs-golang</b>(3), <b>guestfs-java</b>(3), <b><a href="/docs/linux/man/3-guestfs-lua/">guestfs-lua</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-ocaml/">guestfs-ocaml</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-perl/">guestfs-perl</a></b>(3), <b><a href="/docs/linux/man/3-guestfs-python/">guestfs-python</a></b>(3), <b>guestfs-ruby</b>(3), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This manual page contains examples which we hope you will use in your programs. The examples may be freely copied, modified and distributed for any purpose without any restrictions.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
