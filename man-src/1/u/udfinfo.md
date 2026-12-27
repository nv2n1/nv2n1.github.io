---
title: "udfinfo(1)"
name: "udfinfo"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udfinfo/"
description: "udfinfo – show information about UDF filesystem"
---

<p>udfinfo – show information about UDF filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>udfinfo [ options ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>udfinfo</b> shows various information about a UDF filesystem stored either on the block device or in the disk file image. The output from the <b>udfinfo</b> is suitable for parsing by external applications or scripts.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Display the usage and the list of options.  </dd> 
<dt><b>-b,--blocksize=</b><i> block-size </i></dt> 
<dd>Specify the size of blocks in bytes. Valid block size for a UDF filesystem is a power of two in the range from <i>512</i> to <i>32768</i> and must match a device logical (sector) size. If omitted, <b>udfinfo</b> tries to autodetect block size. First it tries logical (sector) size and then all valid block sizes.  </dd> 
<dt><b>--startblock=</b><i> start-block </i></dt> 
<dd>Specify the block location where the UDF filesystem starts. It is used for calculating the block location of the Volume Recognition Sequence (32 kB after the start block) and the first Anchor Volume Descriptor Pointer (256 blocks after the start block). <p>Normally start block is <i>0</i>, but for Multisession UDF optical discs it is the block location where the last session of Multisession UDF disc starts.</p> <p>If omitted, <b>udfinfo</b> for optical disc tries to detect start block of the last session from disc Table Of Contents. Otherwise value <i>0</i> is used.</p> <p>For accessing some previous session of Multisession UDF optical disc, it is required to specify correct block where that previous session starts. And also to specify where that session ends via <b>--lastblock</b> option.</p> <p>For Multisession UDF disc images stored in file there is no way to detect where the last session starts and therefore it is necessary to specify the correct start block location manually from the original optical disc Table Of Contents.</p> <p>(Option available since udfinfo 2.3)</p>  </dd> 
<dt><b>--lastblock=</b><i> last-block </i></dt> 
<dd>Specify the block location where the UDF filesystem ends. It is used for calculating the block location of second and third Anchor Volume Descriptor Pointer (256 blocks prior the last block and the last block itself). <p>Normally last block is <i>number of disk blocks minus one</i>, but for Multisession UDF optical discs when reading different session than the last one (specified by <b>--startblock</b>) it is the block location where the specified session ends.</p> <p>If omitted, <b>udfinfo</b> for optical disc tried to detect the last recorded block with fallback to the last block of device or disk file image.</p> <p>For accessing some previous session of Multisession UDF optical disc, it is required to specify correct value for both <b>--startblock</b> and <b>--lastblock</b> options.</p> <p>(Option available since udfinfo 2.3)</p>  </dd> 
<dt><b>--vatblock=</b><i> vat-block </i></dt> 
<dd>Specify the block location of the Virtual Allocation Table. Virtual Allocation Table is present only on UDF disks with Virtual Partition Map and must be at the last written/recorded disk block. <p>If omitted, <b>udfinfo</b> for optical disc tries to detect the last recorded block with fallback to the last block of block device or disk file image or block specified by <b>--lastblock</b>. In most cases, this fallback does not have to work and for disk file images with Virtual Allocation Table it is necessary to specify the correct location.</p> <p>Virtual Allocation Table contains locations of UDF disk blocks needed to read data storage, determinate used and free space blocks, read File Set Identifier and calculate Windows-specific Volume Serial Number. Also, it contains Logical Volume Identifier and overwrite previously stored in Logical Volume Descriptor.</p>  </dd> 
<dt><b>--locale</b></dt> 
<dd>Encode UDF string identifiers on output according to current locale settings (default).  </dd> 
<dt><b>--u8</b></dt> 
<dd>Encode UDF string identifiers on output to 8-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to Latin1 (ISO-8859-1) encoding. This will work only for strings which all Unicode code points are below U+100.  </dd> 
<dt><b>--u16</b></dt> 
<dd>Encode UDF string identifiers on output to 16-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to UTF-16BE.  </dd> 
<dt><b>--utf8</b></dt> 
<dd>Encode UDF string identifiers on output to UTF-8.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>udfinfo</b> returns 0 if successful, non-zero if there are problems like a block device does not contain UDF filesystem.</p>
 <h2>OUTPUT FORMAT</h2>
<p>First part of the <b>udfinfo</b> standard output contains information in <i>key</i>=<i>value</i> format. List of all keys with their meaning are in the following table:</p>
 <dl> 
<dt><i>filename</i></dt> 
<dd>File name of the selected block device or disk file image</dd> 
<dt><i>label</i></dt> 
<dd>label is an alias for <i>lvid</i>, see <b>udflabel</b>(8) section <b>UDF LABEL AND UUID</b></dd> 
<dt><i>uuid</i></dt> 
<dd>UUID are first 16 hexadecimal lowercase digits of <i>fullvsid</i>, but see <b>udflabel</b>(8) section <b>UDF LABEL AND UUID</b></dd> 
<dt><i>lvid</i></dt> 
<dd>UDF Logical Volume Identifier stored in UDF Logical Volume Descriptor</dd> 
<dt><i>vid</i></dt> 
<dd>UDF Volume Identifier stored in UDF Primary Volume Descriptor</dd> 
<dt><i>vsid</i></dt> 
<dd><i>fullvsid</i> after <i>uuid</i> part, typically 17.–127. character</dd> 
<dt><i>fsid</i></dt> 
<dd>UDF File Set Identifier stored in UDF File Set Descriptor</dd> 
<dt><i>fullvsid</i></dt> 
<dd>UDF Volume Set Identifier stored in UDF Primary Volume Descriptor</dd> 
<dt><i>owner</i></dt> 
<dd>UDF Logical Volume Info1 stored in UDF Implementation Use Volume Descriptor, represents Owner name, person creating the medium or filesystem (available since udfinfo 2.3)</dd> 
<dt><i>organization</i></dt> 
<dd>UDF Logical Volume Info2 stored in UDF Implementation Use Volume Descriptor, represents Organization name responsible for creating the medium or filesystem (available since udfinfo 2.3)</dd> 
<dt><i>contact</i></dt> 
<dd>UDF Logical Volume Info3 stored in UDF Implementation Use Volume Descriptor, represents Contact information for the medium or filesystem (available since udfinfo 2.3)</dd> 
<dt><i>appid</i></dt> 
<dd>UDF Application Identifier stored in UDF Primary Volume Descriptor, identifies application that created medium or filesystem (available since udfinfo 2.3)</dd> 
<dt><i>impid</i></dt> 
<dd>UDF Developer Identifier stored in UDF Implementation Identifier of UDF Primary Volume Descriptor, uniquely identifies the implementation which created medium or filesystem (available since udfinfo 2.3)</dd> 
<dt><i>winserialnum</i></dt> 
<dd>Windows-specific Volume Serial Number</dd> 
<dt><i>blocksize</i></dt> 
<dd>UDF block size</dd> 
<dt><i>blocks</i></dt> 
<dd>Number of all blocks on the selected block device or disk file image</dd> 
<dt><i>usedblocks</i></dt> 
<dd>Number of used space blocks on UDF disk for data storage</dd> 
<dt><i>freeblocks</i></dt> 
<dd>Number of free space blocks on UDF disk for data storage</dd> 
<dt><i>behindblocks</i></dt> 
<dd>Number of blocks which are behind the last block used by UDF disk</dd> 
<dt><i>numfiles</i></dt> 
<dd>Number of stored files on UDF disk</dd> 
<dt><i>numdirs</i></dt> 
<dd>Number of stored directories on UDF disk</dd> 
<dt><i>udfrev</i></dt> 
<dd>UDF revision needed for reading UDF disk</dd> 
<dt><i>udfwriterev</i></dt> 
<dd>UDF revision needed for writing or modifying UDF disk</dd> 
<dt><i>startblock</i></dt> 
<dd>Block location where the UDF filesystem starts (visible only when non-zero, available since udfinfo 2.3)</dd> 
<dt><i>lastblock</i></dt> 
<dd>Block location where the UDF filesystem ends (visible only when it is not same as the last block on disk, available since udfinfo 2.3)</dd> 
<dt><i>vatblock</i></dt> 
<dd>Block location of the UDF Virtual Allocation Table (visible only when available)</dd> 
<dt><i>integrity</i></dt> 
<dd>UDF integrity of Logical Volume, one of: <i>opened</i>, <i>closed</i>, <i>unknown</i></dd> 
<dt><i>accesstype</i></dt> 
<dd>UDF Access Type, one of: <i>overwritable</i>, <i>rewritable</i>, <i>writeonce</i>, <i>readonly</i>, <i>pseudo-overwritable</i>, <i>unknown</i></dd> 
<dt><i>softwriteprotect</i></dt> 
<dd>Status of UDF SoftWriteProtect flag, either <i>yes</i> or <i>no</i> (available since udfinfo 2.2)</dd> 
<dt><i>hardwriteprotect</i></dt> 
<dd>Status of UDF HardWriteProtect flag, either <i>yes</i> or <i>no</i> (available since udfinfo 2.2)</dd>
</dl> <p>When UDF integrity is not <i>closed</i> it means that the UDF disk was not properly unmounted, is in an inconsistent state and needs repairing.</p>
<p>When either <i>softwriteprotect</i> or <i>hardwriteprotect</i> flag is set then UDF disk should be treated as read-only.</p>
<p>All UDF string identifiers are stored on UDF disk in Unicode, therefore they are locale or code page agnostic. Options <b>--locale</b>, <b>--u8</b>, <b>--u16</b> and <b>--utf8</b> controls how are identifiers encoded on output.</p>
<p>All newline characters from the UDF string identifiers are removed, so it is guaranteed that the newline character is present only as a separator.</p>
<p>Second part of the <b>udfinfo</b> standard output contains list of UDF block types stored on device, one per line in the following format:</p>

<p>start=<i>block-num</i>, blocks=<i>block-count</i>, type=<i>block-type</i></p>
<p>With meaning that <i>block-type</i> starts at UDF block <i>block-num</i> and span <i>block-count</i> blocks on device.</p>
<p>Windows-specific <i>Volume Serial Number</i> is a non-standard 32-bit checksum, calculated as four separate 8-bit XOR checksums of 512 bytes long UDF File Set Descriptor. Therefore, it cannot be set or changed as opposed to UUID which is 64-bit long. This non-standard checksum is used only by Windows systems (since Windows 98 era when it was introduced) and can be displayed on Windows systems by applications like <b>vol</b>, <b>dir</b> or <b>fsutil.exe</b>.</p>
 <h2>LIMITATIONS</h2>
<p><b>udfinfo</b> prior to version 2.3 was unable to handle Multisession UDF discs correctly. It always printed only information about the first session (the oldest one) and not about the last session (the most recent).</p>
<p><b>udfinfo</b> prior to version 2.2 was unable to print Unicode strings with code points above U+FFFF correctly.</p>
<p><b>udfinfo</b> prior to version 2.2 was unable to read Metadata Partition. Therefore, determining used and free space blocks, reading File Set Identifier and calculating Windows-specific Volume Serial Number did not have to be available or correctly calculated for disks with UDF revisions higher than 2.01 which had Metadata Partition.</p>
<p><b>udfinfo</b> prior to version 2.1 was unable to read Virtual Allocation Table stored outside of Information Control Block. Therefore above limitation applied also for some Write Once media.</p>
 <h2>AUTHOR</h2>
<pre>Pali Rohár &lt;pali.rohar@gmail.com&gt;</pre>
 <h2>AVAILABILITY</h2>
<p><b>udfinfo</b> is part of the udftools package since version 2.0 and is available from https://github.com/pali/udftools/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkudffs/">mkudffs</a></b>(8), <b><a href="/docs/linux/man/8-pktsetup/">pktsetup</a></b>(8), <b>udflabel</b>(8), <b><a href="/docs/linux/man/1-cdrwtool/">cdrwtool</a></b>(1), <b><a href="/docs/linux/man/1-wrudf/">wrudf</a></b>(1)</p>
