---
title: "mkudffs(8)"
name: "mkudffs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkudffs/"
description: "mkudffs – create a UDF filesystem"
---

<p>mkudffs – create a UDF filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkudffs [ options ] device [
    blocks-count ] </code></pre><h2>DESCRIPTION</h2>
<p><b>mkudffs</b> is used to create a UDF filesystem on a device (usually a disk). <i>device</i> is the special file corresponding to the device (e.g. <i>/dev/hdX</i>) or file image. <i>blocks-count</i> is the number of blocks on the device. If omitted, <b>mkudffs</b> automagically figures the filesystem size. The order of options matters. Encoding option must be first and options to override default settings implied by the media type or UDF revision should be after the option they are overriding.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Display the usage and list of options.  </dd> 
<dt><b>-l,--label=</b><i> label </i></dt> 
<dd>Specify the UDF label. UDF label is synonym for specifying both <b>--lvid</b> and <b>--vid</b> options. If omitted, <b>mkudffs</b> label is <i>LinuxUDF</i>. (Option available since mkudffs 1.1)  </dd> 
<dt><b>-u,--uuid=</b><i> uuid </i></dt> 
<dd>Specify the UDF uuid. It must be exactly 16 hexadecimal lowercase digits and is used for first 16 characters of <b>--fullvsid</b> option. If omitted, <b>mkudffs</b> uuid is generated from local time and a random number. (Option available since mkudffs 1.1)  </dd> 
<dt><b>-b,--blocksize=</b><i> block-size </i></dt> 
<dd>Specify the size of blocks in bytes. Valid block size for a UDF filesystem is power of two in range from <i>512</i> to <i>32768</i> and must match a device logical (sector) size. If omitted, <b>mkudffs</b> block size is set to device logical block (sector) size. If logical block (sector) size is unknown (e.g. when creating disk image) then for <b>--media-type</b>=<i>hd</i> is used block size <i>512</i> and for other media types <i>2048</i>. (Prior to mkudffs 1.1 default value was always 2048 independently of <b>--media-type</b>)  </dd> 
<dt><b>-m,--media-type=</b><i> media-type </i></dt> 
<dd>Specify the media type. Must be specified before <b>--udfrev</b>. Default value is autodetected. When autodetection does not work (e.g. when creating disk image) then <i>hd</i> value is assumed. Valid media types are:</dd>
</dl> <dl> 
<dt><i>hd</i></dt> 
<dd>HD (Hard Disk)</dd> 
<dt><i>worm</i></dt> 
<dd>WORM (Write Once Read Many)</dd> 
<dt><i>mo</i></dt> 
<dd>MO (Magneto Optical)</dd> 
<dt><i>cd</i></dt> 
<dd>CD-ROM (CD Read-Only Memory)</dd> 
<dt><i>cdr</i></dt> 
<dd>CD-R (CD Recordable)</dd> 
<dt><i>cdrw</i></dt> 
<dd>CD-RW (CD Read-Write)</dd> 
<dt><i>dvd</i></dt> 
<dd>DVD-ROM (DVD Read-Only Memory)</dd> 
<dt><i>dvdr</i></dt> 
<dd>DVD-R (DVD Recordable)</dd> 
<dt><i>dvdrw</i></dt> 
<dd>DVD-RW (DVD Read-Write)</dd> 
<dt><i>dvdram</i></dt> 
<dd>DVD-RAM (DVD Random Access Memory)</dd> 
<dt><i>bdr</i></dt> 
<dd>BD-R (Blu-ray Disc Recordable)</dd>
</dl> 
<p>(Short option variant <b>-m</b> and values <i>cd</i>, <i>dvdr</i>, <i>bdr</i> are available since mkudffs 2.0 and autodetection is supported since mkudffs 2.2)</p>

<dl> 
<dt><b>-r,--udfrev=</b><i> udf-revision </i></dt> 
<dd>Specify the UDF revision to use, either in hexadecimal BCD (e.g. <i>0x0201</i>) or decimal (e.g. <i>2.01</i>) format. Valid revisions are <i>1.01</i>, <i>1.02</i>, <i>1.50</i>, <i>2.00</i>, <i>2.01</i>, <i>2.50</i> and <i>2.60</i>. If omitted, <b>mkudffs</b> UDF revision is <i>2.01</i>, except for Blu-ray Discs which is <i>2.50</i>. UDF revisions higher then <i>2.01</i> are experimental. Option must be specified after <b>--media-type</b>. (Values in decimal format and UDF revisions higher then <i>2.01</i> are supported since mkudffs 2.0, UDF revision 1.01 is supported since mkudffs 2.1)  </dd> 
<dt><b>-n,--no-write</b></dt> 
<dd>Not really, do not write to <i>device</i>. Just simulate and display what would happen with <i>device</i>. Useful for determining the calculated location of different UDF blocks. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--new-file</b></dt> 
<dd>Create a new image file specified by <i>device</i> with <i>blocks-count</i> and fail if file already exists. If omitted, <b>mkudffs</b> creates a new image file only in case it does not exist yet. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--lvid=</b><i> logical-volume-identifier </i></dt> 
<dd>Specify the <i>Logical Volume Identifier</i>. If omitted, <b>mkudffs</b> Logical Volume Identifier is <i>LinuxUDF</i>. Most UDF implementations use this identifier as a disk label.  </dd> 
<dt><b>--vid=</b><i> volume-identifier </i></dt> 
<dd>Specify the <i>Volume Identifier</i>. If omitted, <b>mkudffs</b> Volume Identifier is <i>LinuxUDF</i>.  </dd> 
<dt><b>--vsid=</b><i> volume-set-identifier </i></dt> 
<dd>Specify the 17.–127. character of <i>Volume Set Identifier</i>. If omitted, <b>mkudffs</b> Volume Set Identifier is <i>LinuxUDF</i>.  </dd> 
<dt><b>--fsid=</b><i> file-set-identifier </i></dt> 
<dd>Specify the <i>File Set Identifier</i>. If omitted, <b>mkudffs</b> File Set Identifier is <i>LinuxUDF</i>.  </dd> 
<dt><b>--fullvsid=</b><i> full-volume-set-identifier </i></dt> 
<dd>Specify the full <i>Volume Set Identifier</i>. Overwrite previous <b>--uuid</b> and <b>--vsid</b> options. (Option available since mkudffs 1.1)  </dd> 
<dt><b>--owner=</b><i> owner-name </i></dt> 
<dd>Specify the Owner name, person creating the medium or filesystem. It is stored in UDF Logical Volume Info1, part of UDF Implementation Use Volume Descriptor. (Option available since mkudffs 2.3)  </dd> 
<dt><b>--organization=</b><i> organization-name </i></dt> 
<dd>Specify the Organization name responsible for creating the medium or filesystem. It is stored in UDF Logical Volume Info2, part of UDF Implementation Use Volume Descriptor. (Option available since mkudffs 2.3)  </dd> 
<dt><b>--contact=</b><i> contact-information </i></dt> 
<dd>Specify the Contact information for the medium or filesystem. It is stored in UDF Logical Volume Info3, part of UDF Implementation Use Volume Descriptor. (Option available since mkudffs 2.3)  </dd> 
<dt><b>--uid=</b><i> uid </i></dt> 
<dd>Specify the uid of the root (/) directory. If omitted, <b>mkudffs</b> uid is <i>0</i>. Special value <i>-1</i> means invalid or not specified uid. (Option available since mkudffs 1.1)  </dd> 
<dt><b>--gid=</b><i> gid </i></dt> 
<dd>Specify the gid of the root (/) directory. If omitted, <b>mkudffs</b> gid is <i>0</i>. Special value <i>-1</i> means invalid or not specified gid. (Option available since mkudffs 1.1)  </dd> 
<dt><b>--mode=</b><i> mode </i></dt> 
<dd>Specify permissions in octal mode bits of the root (/) directory. If omitted, <b>mkudffs</b> mode is <i>0755</i>. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--read-only</b></dt> 
<dd>This option specify that the whole UDF disk should be treated as read-only. It sets <i>SoftWriteProtect</i> domain flag in <i>Logical Volume Descriptor</i> and in <i>File Set Descriptor</i>. Plus for overwritable media types (<i>hd</i>, <i>dvdram</i>, <i>dvdrw</i>) set <i>UDF Access Type</i> to read-only. (Option available since mkudffs 2.2)  </dd> 
<dt><b>--bootarea=</b><i> fill </i></dt> 
<dd>Specify how to fill UDF boot area which is the first 32kB of the disk and is not used by UDF itself. Option <i>mbr</i> make sense only when running <b>mkudffs</b> on whole disk, not on just one partition. Valid options are:</dd>
</dl> <dl> 
<dt><i>preserve</i></dt> 
<dd>preserve existing UDF boot area, do not touch it (default for media type different from <i>hd</i>)</dd> 
<dt><i>erase</i></dt> 
<dd>erase existing UDF boot area, fill it by zeros (default for <i>hd</i> media type on partitions and on removable disks)</dd> 
<dt><i>mbr</i></dt> 
<dd>put MBR table with one partition which starts at sector 0 (includes MBR itself) and spans whole disk device, needed only for non-removable hard disks used on Microsoft Windows systems (default for <i>hd</i> media type on non-removable hard disk without partitions), see section <b>WHOLE DISK VS PARTITION</b></dd> 
<dt><i>mbr:</i><b>sec-size</b></dt> 
<dd>same as <i>mbr</i> but explicitly set MBR sector size to <i>sec-size</i> value, default <i>sec-size</i> is device logical block (sector) size with fallback to size <i>512</i> bytes</dd>
</dl> 
<p>(Option available since mkudffs 2.0)</p>

<dl> 
<dt><b>--strategy=</b><i> strategy </i></dt> 
<dd>Specify the allocation strategy to use. Valid strategies are <i>4</i> and <i>4096</i>. If omitted, <b>mkudffs</b> strategy is based on the <b>--media-type</b>.  </dd> 
<dt><b>--spartable, --spartable=</b><i> spartable-number </i></dt> 
<dd>Enable usage Sparing Table. Optionally specify also the number of sparing tables. Valid numbers are <i>1–4</i>. When the spartable number is omitted then two tables are written to the disc. If the option is omitted then usage of Sparing Table depends on the media type. (Option prior to mkudffs 2.0 was available only for <i>cdrw</i> media type)  </dd> 
<dt><b>--sparspace=</b><i> num-of-entires </i></dt> 
<dd>Specify the number of entries in Sparing Table. If omitted, the default number of entries is <i>1024</i>, but depends on the media type. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--packetlen=</b><i> length </i></dt> 
<dd>Packet length in a number of blocks used for alignment. All continuous UDF structures would be aligned to packets. It specifies also the size of the Sparing Space and packet length in Sparing Table. It should match the device ECC/packet length. If omitted, default value for DVD discs is <i>16</i> blocks, for CD/BD discs it is <i>32</i> blocks and otherwise <i>1</i> block. (Option prior to mkudffs 2.1 was available only for <i>cdrw</i> and <i>dvdrw</i> media types)  </dd> 
<dt><b>--vat</b></dt> 
<dd>Enable usage of Virtual Allocation Table (VAT). If omitted, usage depends on the media type. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--startblock=</b><i> start-block </i></dt> 
<dd>Specify the block location where the UDF filesystem starts. <p>Normally start block is <i>0</i>, but when creating second or higher session for Multisession UDF optical disc it is the block location where that new session starts.</p> <p>When updating existing Multisession UDF image file, <b>mkudffs</b> overwrites only data blocks for a new session at start block position in the image file.</p> <p>When creating a new UDF image file, <b>mkudffs</b> stores only data blocks for a new session at beginning of the image file. Therefore data for start block would be written to the zero block instead of the start block. Such image without leading blocks (where are located previous sessions) is suitable for burning a new session to the optical disc. But it cannot be read or detected by any UDF tool until leading zero blocks (or previous sessions) are prepended to the image file.</p> <p>For calculating position where a new session of particular optical disc should start is required to use software which would be used for burning newly created image. So for example, if for burning is used <b><a href="/docs/linux/man/1-wodim/">wodim</a></b>(1) then second value on output from <b>wodim -msinfo</b> call is start block. Accordingly for <b>cdrecord</b>(1) call <b>cdrecord -msinfo</b> or for <b><a href="/docs/linux/man/1-cdrdao/">cdrdao</a></b>(1) call <b>cdrdao msinfo</b> or for <b>xorriso</b>(1) call <b>xorriso -as cdrecord dev=/dev/cdrw -msinfo</b>.</p> <p>(Option available since mkudffs 2.3)</p>  </dd> 
<dt><b>--minblocks=</b><i> min-num-of-blocks </i></dt> 
<dd>Specify minimal number of blocks to write on disc with Virtual Allocation Table. <p>This option affects block position where is written Virtual Allocation Table. And in case option <b>--closed</b> is used then also it affects block position of the second Anchor Volume Descriptor Pointer.</p> <p>Default value for <i>cdr</i> media type is 300. This is safe default to allow burning CD-R disc image in Track-at-Once mode. This mode requires to burn image with minimal size of 300 sectors. Burning CD-R discs in other modes (e.g. Disc-at-Once or Packet-Writing) may allow to allow to use also smaller disc images.</p> <p>For all other media types there is no default minimal limit.</p> <p>(Option available since mkudffs 2.3)</p>  </dd> 
<dt><b>--closed</b></dt> 
<dd>Close disc with Virtual Allocation Table. AVDP is written also to the end of the disc. By default, the disc with Virtual Allocation Table is not closed.  </dd> 
<dt><b>--space=</b><i> space </i></dt> 
<dd>Specify the Space Set. <i>Unallocated</i> Space Set is used for media which blocks may be allocated immediately. <i>Freed</i> Space Set is used for media which blocks needs to be specially prepared/erased before allocation. In Space <i>Table</i> is stored list of unallocated extents. In Space <i>Bitmap</i> is stored bitmap of unallocated blocks. Not used for VAT.</dd>
</dl> <dl> 
<dt><i>freedbitmap</i></dt> 
<dd>Freed Bitmap</dd> 
<dt><i>freedtable</i></dt> 
<dd>Freed Table</dd> 
<dt><i>unallocbitmap</i></dt> 
<dd>Unallocated Bitmap (default)</dd> 
<dt><i>unalloctable</i></dt> 
<dd>Unallocated Table</dd>
</dl> 
<dl> 
<dt><b>--ad=</b><i> ad </i></dt> 
<dd>Specify the Allocation Descriptors of the root (/) directory.</dd>
</dl> <dl> 
<dt><i>inicb</i></dt> 
<dd>Allocation Descriptors in ICB (default)</dd> 
<dt><i>short</i></dt> 
<dd>Short Allocation Descriptors</dd> 
<dt><i>long</i></dt> 
<dd>Long Allocation Descriptors</dd>
</dl> 
<dl> 
<dt><b>--noefe</b></dt> 
<dd>Don't Use Extended File Entries for the root (/) directory. Affects only UDF 2.00 or higher. Must be specified after <b>--udfrev</b>.  </dd> 
<dt><b>--locale</b></dt> 
<dd>Treat identifier string options as strings encoded according to the current locale settings (default). Must be specified as the first argument. (Option available since mkudffs 2.0)  </dd> 
<dt><b>--u8</b></dt> 
<dd>Treat identifier string options as strings encoded in 8-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to Latin1 (ISO-8859-1). Must be specified as first argument.  </dd> 
<dt><b>--u16</b></dt> 
<dd>Treat identifier string options as strings encoded in 16-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to UTF-16BE. Note that it is not possible to include zero byte in command line options, therefore any character which has at least one zero byte cannot be supplied (this applies to all Latin1 characters). Must be specified as the first argument.  </dd> 
<dt><b>--utf8</b></dt> 
<dd>Treat identifier string options as strings encoded in UTF-8. Must be specified as the first argument. (Prior to mkudffs 2.0 this was default option)  </dd>
</dl> <h2>COMPATIBILITY</h2> <h3>OPERATING SYSTEMS SUPPORT</h3>
<p>UDF filesystem is natively supported by large amount of operating systems. See following compatibility table:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td colspan="2" style="text-align: center; border-right-style: solid;">Operating system</td> <td colspan="2" style="text-align: center;">Maximum UDF revision for</td> </tr> <tr style="border-bottom-style: double;"> <td style="text-align: center; border-right-style: solid;">Name</td> <td style="text-align: center; border-right-style: solid;">Version</td> <td style="text-align: center; border-right-style: solid;">read</td> <td style="text-align: center;">write</td> </tr> <tr> <td rowspan="3" style="border-right-style: solid;">Linux</td> <td style="border-right-style: solid;">2.3.17 – 2.4.5</td> <td style="text-align: center; border-right-style: solid;">2.00</td> <td style="text-align: center;">2.00</td> </tr> <tr> <td style="border-right-style: solid;">2.4.6 – 2.6.25</td> <td style="text-align: center; border-right-style: solid;">2.01</td> <td style="text-align: center;">2.01</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2.6.26 (and new)</td> <td style="text-align: center; border-right-style: solid;">2.50</td> <td style="text-align: center;">2.01</td> </tr> <tr> <td rowspan="4" style="border-right-style: solid;">Windows</td> <td style="border-right-style: solid;">98/Me</td> <td style="text-align: center; border-right-style: solid;">1.02</td> <td style="text-align: center;">none</td> </tr> <tr> <td style="border-right-style: solid;">2000</td> <td style="text-align: center; border-right-style: solid;">1.50</td> <td style="text-align: center;">none</td> </tr> <tr> <td style="border-right-style: solid;">XP</td> <td style="text-align: center; border-right-style: solid;">2.01</td> <td style="text-align: center;">none</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Vista (and new)</td> <td style="text-align: center; border-right-style: solid;">2.60</td> <td style="text-align: center;">2.50</td> </tr> <tr> <td rowspan="2" style="border-right-style: solid;">Mac OS</td> <td style="border-right-style: solid;">8.1 – 8.5</td> <td style="text-align: center; border-right-style: solid;">1.02</td> <td style="text-align: center;">none</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8.6 – 9.2</td> <td style="text-align: center; border-right-style: solid;">1.50</td> <td style="text-align: center;">1.50</td> </tr> <tr> <td rowspan="3" style="border-right-style: solid;">Mac OS X</td> <td style="border-right-style: solid;">10.0 – 10.3</td> <td style="text-align: center; border-right-style: solid;">1.50</td> <td style="text-align: center;">1.50</td> </tr> <tr> <td style="border-right-style: solid;">10.4</td> <td style="text-align: center; border-right-style: solid;">2.01</td> <td style="text-align: center;">2.01</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">10.5 (and new)</td> <td style="text-align: center; border-right-style: solid;">2.60</td> <td style="text-align: center;">2.50</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">FreeBSD</td> <td style="border-right-style: solid;">5 (and new)</td> <td style="text-align: center; border-right-style: solid;">1.50</td> <td style="text-align: center;">none</td> </tr> <tr> <td rowspan="2" style="border-right-style: solid;">NetBSD</td> <td style="border-right-style: solid;">4.0</td> <td style="text-align: center; border-right-style: solid;">2.60</td> <td style="text-align: center;">none</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5.0 (and new)</td> <td style="text-align: center; border-right-style: solid;">2.60</td> <td style="text-align: center;">2.60</td> </tr> <tr> <td rowspan="3" style="border-right-style: solid;">OpenBSD</td> <td style="border-right-style: solid;">3.8 – 3.9</td> <td style="text-align: center; border-right-style: solid;">1.02</td> <td rowspan="3" style="text-align: center;">none</td> </tr> <tr> <td style="border-right-style: solid;">4.0 – 4.6</td> <td style="text-align: center; border-right-style: solid;">1.50</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4.7 (and new)</td> <td style="text-align: center; border-right-style: solid;">2.60</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Solaris</td> <td style="border-right-style: solid;">7 (and new)</td> <td style="text-align: center; border-right-style: solid;">1.50</td> <td style="text-align: center;">1.50</td> </tr> <tr> <td style="border-right-style: solid;">AIX</td> <td style="border-right-style: solid;">5.2 (and new)</td> <td style="text-align: center; border-right-style: solid;">2.01</td> <td style="text-align: center;">2.01</td> </tr>
</table>
<p>Note that Windows 98 and Windows Me can read UDF filesystem only from CD and DVD optical discs, not from hard disks.</p>
 <h3>BLOCK SIZE</h3>
<p>In most cases, operating systems are unable to mount UDF filesystem if UDF block size differs from logical sector size of the device. Typically hard disks have sector size 512 bytes and optical media 2048 bytes. Therefore UDF block size must match the logical sector size of the device.</p>
<p>Linux kernel prior to version 2.6.30 used hardcoded UDF block size of 2048 bytes independently of logical sector size, therefore it was not able to automatically mount UDF filesystem if block size differed from 2048. Since 2.6.30 and prior to 4.11 Linux kernel used a logical sector size of the device as UDF block size, plus it tried fallback to 2048. Since 4.11 it uses logical sector size and fallbacks to any valid block size between logical sector size and 4096. Therefore since version 2.6.30 Linux kernel can automatically mount UDF filesystems correctly if UDF block size matches device logical sector size and since version 4.11 can automatically also mount devices which sector size does not match UDF block size. In any case and also for Linux kernel prior to version 2.6.30, different UDF block size (which is not autodetected) can be manually specified via <b>bs</b>=<i>blocksize</i> mount parameter.</p>
 <h3>WHOLE DISK VS PARTITION</h3>
<p>UDF filesystem is supposed to be formatted on the whole media and not to the partitioned hard disk. Mac OS X systems enforce this rule and reject to automatically mount UDF filesystem unless it is formatted on the whole unpartitioned hard disk. Possible partition table (e.g. MBR or GPT) on disk with valid UDF filesystem is ignored. On the other hand, Microsoft Windows systems are unable to detect non-removable hard disks without MBR or GPT partition table. Removable disks do not have this restriction. A consequence is that non-removable hard disks formatted to UDF by Windows Vista+ are not recognized by Mac OS X systems and vice-versa. Note that manual mount of UDF partition on partitioned hard disk on Mac OS X system is possible and working (e.g. by running commands: mkdir /Volumes/DriveName &amp;&amp; mount_udf /dev/disk1s1 /Volumes/DriveName). But there is no known way to mount an unpartitioned non-removable disk on Windows system.</p>
<p>Thanks to reserved and unused UDF boot area (first 32kB of UDF filesystem) it is possible to deal with this problem, by putting MBR on such non-removable hard disk just for compatibility reasons with Windows. Such MBR table would contain one partition which starts at sector 0 (includes MBR itself) and spans whole disk device. So the whole disk device and also the first partition on disk points to same sectors. Therefore UDF filesystem can be mounted either from whole disk device (needed for Mac OS X systems) or from first partition (needed for Microsoft Windows systems).</p>
<p>Linux kernel ignores MBR table if contains partition which starts at sector 0. Normally Linux kernel can detect and mount UDF filesystem either on a partition or on whole disk device. It does not have any restrictions.</p>
<p><b>mkudffs</b> option <b>--bootarea</b>=<i>mbr</i> put such MBR table for compatibility with Microsoft Windows systems into disk when formatting.</p>
 <h3>LINUX LABEL BUGS</h3>
<p>In most cases <i>Logical Volume Identifier</i> is used as UDF label. But Linux libblkid prior to version 2.26 used <i>Volume Identifier</i>. Therefore <b>mkudffs</b> <b>--label</b> for compatibility reasons set both <i>Logical</i> <i>Volume Identifier</i> and <i>Volume Identifier</i>.</p>
<p>Linux libblkid prior to version 2.30 incorrectly processed non-ASCII identifier strings encoded in 8-bit OSTA Compressed Unicode format. Therefore <b>mkudffs</b> since version 2.0 for compatibility reasons tries to encode a non-ASCII identifier strings in 16-bit OSTA Compressed Unicode format and then fallbacks to 8-bit format.</p>
<p>For more information about UDF Label and UUID see <b>udflabel</b>(8) section <b>UDF LABEL AND UUID</b>.</p>
 <h2>EXIT STATUS</h2>
<p><b>mkudffs</b> returns 0 if successful, non-zero if there are problems.</p>
 <h2>LIMITATIONS</h2>
<p><b>mkudffs</b> cannot create UDF 2.50 Metadata partition, therefore it does not support UDF revisions higher than 2.01 for non Write Once media yet. So there is no support for Blu-ray discs which needs UDF 2.50 (except for Blu-ray Disc Recordable which does not require Metadata partition).</p>
<p><b>mkudffs</b> prior to version 2.2 was unable to process Unicode strings with code points above U+FFFF. When option <b>--utf8</b> was specified then input strings were limited to 3-byte UTF-8 sequences and when option <b>--u16</b> was specified then input strings were limited just to UCS-2BE strings (subset of UTF-16BE).</p>
 <h2>BUGS</h2>
<p><b>mkudffs</b> prior to version 1.1 was unable to process non-ASCII characters from identifier strings in <b>--utf8</b> mode, <b>--vsid</b> option was completely broken and <b>--blocksize</b> must have been manually specified for hard disks as default value was hardcoded for optical disks. <b>mkudffs</b> prior to version 2.0 generated broken and unreadable <i>cdr</i> disc images.</p>
 <h2>AUTHOR</h2>
<pre>Ben Fennema
Pali Rohár &lt;pali.rohar@gmail.com&gt;</pre>
 <h2>AVAILABILITY</h2>
<p><b>mkudffs</b> is part of the udftools package and is available from https://github.com/pali/udftools/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pktsetup/">pktsetup</a></b>(8), <b>udflabel</b>(8), <b><a href="/docs/linux/man/1-cdrwtool/">cdrwtool</a></b>(1), <b>udfinfo</b>(1), <b><a href="/docs/linux/man/1-wrudf/">wrudf</a></b>(1)</p>
