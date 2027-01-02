---
title: "nobodd-prep(1)"
name: "nobodd-prep"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nobodd-prep/"
description: "nobodd-prep – nobodd-prep - prepare an OS image for NBD netboot"
---

<p>nobodd-prep – nobodd-prep - prepare an OS image for NBD netboot</p>
<p>Customizes an OS image to prepare it for netbooting via TFTP. Specifically, this expands the image to a specified size (the assumption being the image is a copy of a minimally sized template image), then updates the kernel command line on the boot partition to point to an NBD server.</p> <h2>SYNOPSIS</h2>
<pre><code>usage: nobodd-prep [-h] [--version] [-s SIZE] [--nbd-host HOST]
                   [--nbd-name NAME] [--cmdline NAME]
                   [--boot-partition NUM] [--root-partition NUM]
                   [-C PATH] [-R PATH] image</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>image</b></dt> 
<dd>The target image to customize</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd>
</dl><dl> 
<dt><b>-s SIZE, --size SIZE</b></dt> 
<dd>The size to expand the image to; default: 16GB</dd>
</dl><dl> 
<dt><b>--nbd-host HOST</b></dt> 
<dd>The hostname of the nbd server to connect to for the root device; defaults to the local machine's FQDN</dd>
</dl><dl> 
<dt><b>--nbd-name NAME</b></dt> 
<dd>The name of the nbd share to use as the root device; defaults to the stem of the <i>image</i> name</dd>
</dl><dl> 
<dt><b>--cmdline NAME</b></dt> 
<dd>The name of the file containing the kernel command line on the boot partition; default: <b>cmdline.txt</b></dd>
</dl><dl> 
<dt><b>--boot-partition NUM</b></dt> 
<dd>Which partition is the boot partition within the image; default is the first FAT partition (identified by partition type) found in the image</dd>
</dl><dl> 
<dt><b>--root-partition NUM</b></dt> 
<dd>Which partition is the root partition within the image default is the first non-FAT partition (identified by partition type) found in the image</dd>
</dl><dl> 
<dt><b>-C PATH, --copy PATH</b></dt> 
<dd>Copy the specified file or directory into the boot partition. This may be given multiple times to specify multiple items to copy</dd>
</dl><dl> 
<dt><b>-R PATH, --remove PATH</b></dt> 
<dd>Delete the specified file or directory within the boot partition. This may be given multiple times to specify multiple items to delete</dd>
</dl><dl> 
<dt><b>--serial HEX</b></dt> 
<dd>Defines the serial number of the Raspberry Pi that will be served this image. When this option is given, a board configuration compatible with <b>nobodd-tftpd</b> may be output with <b>--tftpd-conf</b></dd>
</dl><dl> 
<dt><b>--tftpd-conf FILE</b></dt> 
<dd>If specified, write a board configuration compatible with <b>nobodd-tftpd</b> to the specified file; requires <b>--serial</b> to be given. If &quot;-&quot; is given, output is written to stdout.</dd>
</dl><dl> 
<dt><b>--nbd-conf FILE</b></dt> 
<dd>If specified, write a share configuration compatible with <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nbd-server.1.html&gt;</b> to the specified file. If &quot;-&quot; is given, output is written to stdout.</dd>
</dl><h2>USAGE</h2>
<p>Typically <b>nobodd-prep</b> is called with a base OS image. For example, if <b>ubuntu-24.04-server.img.xz</b> is the Ubuntu 24.04 Server for Raspberry image, we would decompress it (we can only work on uncompressed images), use the tool to expand it to a reasonable disk size (e.g. 16GB like an SD card), and customize the kernel command line to look for the rootfs on our NBD server:</p> 
<pre>$ ls -l ubuntu-24.04-server.img.xz
-rw-rw-r-- 1 dave dave 1189280360 Oct 12 00:44 ubuntu-24.04-server.img.xz
$ unxz ubuntu-24.04-server.img.xz
$ ls -l ubuntu-24.04-server.img
-rw-rw-r-- 1 dave dave 3727687680 Oct 12 00:44 ubuntu-24.04-server.img
$ fdisk -l ubuntu-24.04-server.img
Disk ubuntu-24.04-server.img: 3.47 GiB, 3727687680 bytes, 7280640 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x1634ec00
Device                   Boot   Start     End Sectors  Size Id Type
ubuntu-24.04-server.img1 *       2048 1050623 1048576  512M  c W95 FAT32 (LBA)
ubuntu-24.04-server.img2      1050624 7247259 6196636    3G 83 Linux
$ mkdir mnt
$ sudo mount -o loop,offset=$((2048*512)),sizelimit=$((1048576*512)) ubuntu-24.04-server.img mnt/
[sudo] Password:
$ cat mnt/cmdline.txt
console=serial0,115200 multipath=off dwc_otg.lpm_enable=0 console=tty1 root=LABEL=writable rootfstype=ext4 rootwait fixrtc
$ sudo umount mnt/
$ nobodd-prep --size 16GB ubuntu-24.04-server.img
$ ls -l ubuntu-24.04-server.img --nbd-host myserver --nbd-name ubuntu
-rw-rw-r-- 1 dave dave 17179869184 Feb 27 13:11 ubuntu-24.04-server.img
$ sudo mount -o loop,offset=$((2048*512)),sizelimit=$((1048576*512)) ubuntu-24.04-server.img mnt/
[sudo] Password:
$ cat mnt/cmdline.txt
ip=dhcp nbdroot=myserver/ubuntu root=/dev/nbd0p2 console=serial0,115200 multipath=off dwc_otg.lpm_enable=0 console=tty1 rootfstype=ext4 rootwait fixrtc
$ sudo umount mnt/
</pre>
<p>Note, the only reason we are listing partitions and mounting the boot partition above is to demonstrate the change to the kernel command line in <b>cmdline.txt</b>. Ordinarily, usage of <b>nobodd-prep</b> is as simple as:</p> 
<pre>$ unxz ubuntu-24.04-server.img.xz
$ nobodd-prep --size 16GB ubuntu-24.04-server.img
</pre>
<p>Typically <b>nobodd-prep</b> will detect the boot and root partitions of the image automatically. The boot partition is defined as the first partition that has a FAT partition type &lt;https://en.wikipedia.org/wiki/Partition_type&gt; (on MBR-partitioned &lt;https://en.wikipedia.org/wiki/Master_boot_record&gt; images), or Basic Data &lt;https://en.wikipedia.org/wiki/Microsoft_basic_data_partition&gt; or EFI System &lt;https://en.wikipedia.org/wiki/EFI_system_partition&gt; partition type (on GPT-partitioned &lt;https://en.wikipedia.org/wiki/GUID_Partition_Table&gt; images), which contains a valid FAT file-system (the script tries to determine the FAT-type of the contained file-system, and only counts those partitions on which it can determine a valid FAT-type).</p>
<p>The root partition is the exact opposite; it is defined as the first partition that <i>doesn't</i> have a FAT partition type &lt;https://en.wikipedia.org/wiki/Partition_type&gt; (on MBR-partitioned &lt;https://en.wikipedia.org/wiki/Master_boot_record&gt; images), or Basic Data &lt;https://en.wikipedia.org/wiki/Microsoft_basic_data_partition&gt; or EFI System &lt;https://en.wikipedia.org/wiki/EFI_system_partition&gt; partition type (on GPT-partitioned &lt;https://en.wikipedia.org/wiki/GUID_Partition_Table&gt; images), which contains something <i>other than</i> a valid FAT file-system (again, the script tries to determine the FAT-type of the contained file-system, and only counts those partitions on which it <i>cannot</i> determine a valid FAT-type).</p>
<p>There may be images for which these simplistic definitions do not work. For example, images derived from a NOOBS/PINN &lt;https://github.com/procount/pinn&gt; install may well have several boot partitions for different installed OS'. In this case the boot or root partition (or both) may be specified manually on the command line:</p> 
<pre>$ fdisk -l pinn-test.img
Disk pinn-test.img: 29.72 GiB, 31914983424 bytes, 62333952 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0x2e779525
Device          Boot    Start      End  Sectors  Size Id Type
pinn-test.img1           8192   137215   129024   63M  e W95 FAT16 (LBA)
pinn-test.img2         137216 62333951 62196736 29.7G  5 Extended
pinn-test.img5         139264   204797    65534   32M 83 Linux
pinn-test.img6         204800   464895   260096  127M  c W95 FAT32 (LBA)
pinn-test.img7         466944  4661247  4194304    2G 83 Linux
pinn-test.img8        4669440  5193727   524288  256M 83 Linux
pinn-test.img9        5201920 34480125 29278206   14G 83 Linux
pinn-test.img10      34480128 34998271   518144  253M  c W95 FAT32 (LBA)
pinn-test.img11      35004416 62333951 27329536   13G 83 Linux
$ nobodd-prep --boot-partition 10 --root-partition 11 pinn-test.img
</pre>
<p><b>nobodd-prep</b> also includes several facilities for customizing the boot partition beyond re-writing the kernel's <b>cmdline.txt</b>. Specifically, the <b>--remove</b> and <b>--copy</b> options.</p>
<p>The <b>--remove</b> option can be given multiple times, and tells <b>nobodd-prep</b> to remove the specified files or directories from the boot partition. The <b>--copy</b> option can also be given multiple times, and tells <b>nobodd-prep</b> to copy the specified files or directories into the root of the boot partition. In both cases, directories that are specified are removed or copied recursively.</p>
<p>The <b>--copy</b> option is particularly useful for overwriting the cloud-init &lt;https://cloudinit.readthedocs.io/en/latest/&gt; seeds on the boot partition of Ubuntu Server images, in case you want to provide an initial network configuration, user setup, or list of packages to install on first boot:</p> 
<pre>$ cat user-data
chpasswd:
  expire: true
  users:
  - name: ubuntu
    password: raspberry
    type: text
ssh_pwauth: false
package_update: true
package_upgrade: true
packages:
- avahi-daemon
$ nobodd-prep --copy user-data ubuntu-24.04-server.img
</pre>
<p>There is no need to <b>--remove</b> files you wish to <b>--copy</b>; the latter option will overwrite where necessary. The exception to this is copying directories; if you are copying a directory that already exists in the boot partition, the new content will be merged with the existing content. Files under the directory that share a name will be overwritten, files that do not will be left in place. If you wish to replace the directory wholesale, specify it with <b>--remove</b> as well.</p>
<p>The ordering of options on the command line does <i>not</i> affect the order of operations in the utility. The order of operations in <b>nobodd-prep</b> is strictly as follows:</p> <dl> 
<dt>1.</dt> 
<dd>Detect partitions, if necessary</dd> 
<dt>2.</dt> 
<dd>Re-size the image, if necessary</dd> 
<dt>3.</dt> 
<dd>Remove all items on the boot partition specified by <b>--remove</b></dd> 
<dt>4.</dt> 
<dd>Copy all items specified by <b>--copy</b> into the boot partition</dd> 
<dt>5.</dt> 
<dd>Re-write the <b>root=</b> option in the <b>cmdline.txt</b> file</dd>
</dl><p>This ordering is deliberate, firstly to ensure directories can be replaced (as noted above), and secondly to ensure <b>cmdline.txt</b> can be customized by <b>--copy</b> prior to the customization performed by the utility.</p> <h2>SEE ALSO</h2>
<p><b>nobodd-sh(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nobodd-sh.1.html&gt;</b>, <b>nobodd-tftpd(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nobodd-tftpd.1.html&gt;</b>, <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nbd-server.1.html&gt;</b></p> <h2>BUGS</h2>
<p>Please report bugs at: &lt;https://github.com/waveform80/nobodd/issues&gt;</p> <h2>Author</h2>
<p>Dave Jones</p> <h2>Copyright</h2>
<p>2023-2026 Dave Jones</p>
