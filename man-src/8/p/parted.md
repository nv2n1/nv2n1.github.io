---
title: "parted(8)"
name: "parted"
section: "8"
letter: "p"
url: "/docs/linux/man/8-parted/"
description: "parted – a partition manipulation program"
---

<p>parted – a partition manipulation program</p> <h2>SYNOPSIS</h2>
<pre><code>parted [options] [device [command [options...]...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>parted</b> is a program to manipulate disk partitions. It supports multiple partition table formats, including MS-DOS and GPT. It is useful for creating space for new operating systems, reorganising disk usage, and copying data to new hard disks.</p>
<p>This manual page documents <b>parted</b> briefly. Complete documentation is distributed with the package in GNU Info format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>displays a help message</dd> 
<dt><b>-l, --list</b></dt> 
<dd>lists partition layout on all block devices</dd> 
<dt><b>-m, --machine</b></dt> 
<dd>displays machine parseable output</dd> 
<dt><b>-j, --json</b></dt> 
<dd>displays JSON output</dd> 
<dt><b>-s, --script</b></dt> 
<dd>never prompts for user intervention. Automatically answers 'NO' if a warning is encountered, eg. when shrinking a partition.</dd> 
<dt><b>-f, --fix</b></dt> 
<dd>automatically answer &quot;fix&quot; to exceptions in script mode</dd> 
<dt><b>-v, --version</b></dt> 
<dd>displays the version</dd> 
<dt><b>-a <i>alignment-type</i>, --align <i>alignment-type</i></b></dt> 
<dd>Set alignment for newly created partitions, valid alignment types are:</dd>
</dl> <dl> 
<dt>none</dt> 
<dd>Use the minimum alignment allowed by the disk type.</dd> 
<dt>cylinder</dt> 
<dd>Align partitions to cylinders.</dd> 
<dt>minimal</dt> 
<dd>Use minimum alignment as given by the disk topology information. This and the opt value will use layout information provided by the disk to align the logical partition table addresses to actual physical blocks on the disks. The min value is the minimum alignment needed to align the partition properly to physical blocks, which avoids performance degradation.</dd> 
<dt>optimal</dt> 
<dd>Use optimum alignment as given by the disk topology information. This aligns to a multiple of the physical block size in a way that guarantees optimal performance.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>[device]</b></dt> 
<dd>The block device to be used. When none is given, <b>parted</b> will use the first block device it finds.</dd> 
<dt><b>[command [options]]</b></dt> 
<dd>Specifies the command to be executed. If no command is given, <b>parted</b> will present a command prompt. Possible commands are:</dd>
</dl> <dl> 
<dt><b>help <i>[command]</i></b></dt> 
<dd>Print general help, or help on <i>command</i> if specified.</dd> 
<dt><b>align-check <i>type</i> <i>partition</i></b></dt> 
<dd>Check if <i>partition</i> satisfies the alignment constraint of <i>type</i>. <i>type</i> must be &quot;minimal&quot; or &quot;optimal&quot;.</dd> 
<dt><b>mklabel <i>label-type</i></b></dt> 
<dd>Create a new disklabel (partition table) of <i>label-type</i>. <i>label-type</i> should be one of &quot;aix&quot;, &quot;amiga&quot;, &quot;bsd&quot;, &quot;dvh&quot;, &quot;gpt&quot;, &quot;loop&quot;, &quot;mac&quot;, &quot;msdos&quot;, &quot;pc98&quot;, or &quot;sun&quot;.</dd> 
<dt><b>mkpart [<i>part-type</i> <i>name</i> <i>fs-type</i>] <i>start</i> <i>end</i></b></dt> 
<dd>Create a new partition. <i>part-type</i> may be specified only with msdos and dvh partition tables, it should be one of &quot;primary&quot;, &quot;logical&quot;, or &quot;extended&quot;. <i>name</i> is required for GPT partition tables and <i>fs-type</i> is optional. <i>fs-type</i> can be one of &quot;btrfs&quot;, &quot;exfat&quot;, &quot;ext2&quot;, &quot;ext3&quot;, &quot;ext4&quot;, &quot;fat16&quot;, &quot;fat32&quot;, &quot;hfs&quot;, &quot;hfs+&quot;, &quot;linux-swap&quot;, &quot;ntfs&quot;, &quot;reiserfs&quot;, &quot;udf&quot;, or &quot;xfs&quot;.</dd> 
<dt><b>name <i>partition</i> <i>name</i></b></dt> 
<dd>Set the name of <i>partition</i> to <i>name</i>. This option works only on Mac, PC98, and GPT disklabels. The name can be placed in double quotes, if necessary. And depending on the shell may need to also be wrapped in single quotes so that the shell doesn't strip off the double quotes.</dd> 
<dt><b>print <i>print-type</i></b></dt> 
<dd>Display the partition table. <i>print-type</i> is optional, and can be one of devices, free, list, or all.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit from <b>parted</b>.</dd> 
<dt><b>rescue <i>start</i> <i>end</i></b></dt> 
<dd>Rescue a lost partition that was located somewhere between <i>start</i> and <i>end</i>. If a partition is found, <b>parted</b> will ask if you want to create an entry for it in the partition table.</dd> 
<dt><b>resizepart <i>partition</i> <i>end</i></b></dt> 
<dd>Change the <i>end</i> position of <i>partition</i>. Note that this does not modify any filesystem present in the partition.</dd> 
<dt><b>rm <i>partition</i></b></dt> 
<dd>Delete <i>partition</i>.</dd> 
<dt><b>select <i>device</i></b></dt> 
<dd>Choose <i>device</i> as the current device to edit. <i>device</i> should usually be a Linux hard disk device, but it can be a partition, software raid device, or an LVM logical volume if necessary.</dd> 
<dt><b>set <i>partition</i> <i>flag</i> <i>state</i></b></dt> 
<dd>Change the state of the <i>flag</i> on <i>partition</i> to <i>state</i>. Supported flags are: &quot;boot&quot;, &quot;root&quot;, &quot;swap&quot;, &quot;hidden&quot;, &quot;raid&quot;, &quot;lvm&quot;, &quot;lba&quot;, &quot;legacy_boot&quot;, &quot;irst&quot;, &quot;msftres&quot;, &quot;esp&quot;, &quot;chromeos_kernel&quot;, &quot;bls_boot&quot;, &quot;linux-home&quot;, &quot;no_automount&quot;, &quot;bios_grub&quot;, and &quot;palo&quot;. <i>state</i> should be either &quot;on&quot; or &quot;off&quot;.</dd> 
<dt><b>unit <i>unit</i></b></dt> 
<dd>Set <i>unit</i> as the unit to use when displaying locations and sizes, and for interpreting those given by the user when not suffixed with an explicit unit. <i>unit</i> can be one of &quot;s&quot; (sectors), &quot;B&quot; (bytes), &quot;kB&quot;, &quot;MB&quot;, &quot;KiB&quot;, &quot;MiB&quot;, &quot;GB&quot;, &quot;GiB&quot;, &quot;TB&quot;, &quot;TiB&quot;, &quot;%&quot; (percentage of device size), &quot;cyl&quot; (cylinders), &quot;chs&quot; (cylinders, heads, sectors), or &quot;compact&quot; (megabytes for input, and a human-friendly form for output).</dd> 
<dt><b>toggle <i>partition</i> <i>flag</i></b></dt> 
<dd>Toggle the state of <i>flag</i> on <i>partition</i>.</dd> 
<dt><b>type <i>partition</i> <i>id</i> or <i>uuid</i></b></dt> 
<dd>On MS-DOS set the type aka. partition id of <i>partition</i> to <i>id</i>. The <i>id</i> is a value between &quot;0x01&quot; and &quot;0xff&quot;. On GPT the type-uuid of <i>partition</i> to <i>uuid</i>.</dd> 
<dt><b>disk_set <i>flag</i> <i>state</i></b></dt> 
<dd>Change a <i>flag</i> on the disk to <i>state</i>. A flag can be either &quot;on&quot; or &quot;off&quot;. Some or all of these flags will be available, depending on what disk abel you are using. Supported flags are: &quot;pmbr_boot&quot; on GPT to enable the boot flag on the GPT's protective MBR partition.</dd> 
<dt><b>disk_toggle <i>flag</i></b></dt> 
<dd>Toggle the state of the disk <i>flag</i>.</dd> 
<dt><b>version</b></dt> 
<dd>Display version information and a copyright message.</dd>
</dl> <h2>UNITS</h2>
<p><b>parted</b> will compute sensible ranges for the locations you specify when using units like &quot;GB&quot;, &quot;MB&quot;, etc. Use the sector unit &quot;s&quot; or IEC binary units like &quot;GiB&quot;, &quot;MiB&quot;, to specify exact locations. When you specify start or end values using IEC binary units like &quot;MiB&quot;, &quot;GiB&quot;, &quot;TiB&quot;, etc., <b>parted</b> treats those values as exact, and equivalent to the same number specified in bytes (i.e., with the &quot;B&quot; suffix), in that it provides no helpful range of sloppiness. Contrast that with a partition start request of &quot;4GB&quot;, which may actually resolve to some sector up to 500MB before or after that point. Thus, when creating a partition in an exact location you should use units of bytes (&quot;B&quot;), sectors (&quot;s&quot;), or IEC binary units like &quot;MiB&quot;, &quot;GiB&quot;, but not &quot;MB&quot;, &quot;GB&quot;, etc.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-parted@gnu.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), The <i>parted</i> program is fully documented in the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) format <i>GNU partitioning software</i> manual which is distributed with the parted-doc Debian package.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
