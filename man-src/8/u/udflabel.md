---
title: "udflabel(8)"
name: "udflabel"
section: "8"
letter: "u"
url: "/docs/linux/man/8-udflabel/"
description: "udflabel – show or change UDF filesystem label"
---

<p>udflabel – show or change UDF filesystem label</p>
 <h2>SYNOPSIS</h2>
<pre><code>udflabel [encoding-options] [block-options] [identifier-options] device [new-label]</code></pre><h2>DESCRIPTION</h2>
<p>When <b>udflabel</b> is invoked without <b>identifier-options</b> and without specifying <i>new-label</i> then it shows current label of UDF filesystem on <i>device</i> to standard output terminated by new line. Otherwise it updates UDF filesystem (up to the revision 2.60) on <i>device</i> with new specified identifiers from <b>identifier-options</b>. Specifying <i>new-label</i> is synonym for both <b>--lvid</b> and <b>--vid</b>, see section <b>UDF LABEL AND UUID</b>.</p>
 <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-h,--help</b></dt> 
<dd>Display the usage and the list of options.  </dd>
</dl> <h3>BLOCK OPTIONS</h3>
<dl> 
<dt><b>-b,--blocksize=</b><i> block-size </i></dt> 
<dd>Specify the size of blocks in bytes. Valid block size for a UDF filesystem is a power of two in the range from <i>512</i> to <i>32768</i> and must match a device logical (sector) size. If omitted, <b>udflabel</b> tries to autodetect block size. First it tries logical (sector) size and then all valid block sizes.  </dd> 
<dt><b>--startblock=</b><i> start-block </i></dt> 
<dd>Specify the block location where the UDF filesystem starts. It is used for calculating the block location of the Volume Recognition Sequence (32 kB after the start block) and the first Anchor Volume Descriptor Pointer (256 blocks after the start block). <p>Normally start block is <i>0</i>, but for Multisession UDF optical discs it is the block location where the last session of Multisession UDF disc starts.</p> <p>If omitted, <b>udflabel</b> for optical disc tries to detect start block of the last session from disc Table Of Contents. Otherwise value <i>0</i> is used.</p> <p>For accessing some previous session of Multisession UDF optical disc, it is required to specify correct block where that previous session starts. And also to specify where that session ends via <b>--lastblock</b> option.</p> <p>For Multisession UDF disc images stored in file there is no way to detect where the last session starts and therefore it is necessary to specify the correct start block location manually from the original optical disc Table Of Contents.</p> <p>(Option available since udflabel 2.3)</p>  </dd> 
<dt><b>--lastblock=</b><i> last-block </i></dt> 
<dd>Specify the block location where the UDF filesystem ends. It is used for calculating the block location of second and third Anchor Volume Descriptor Pointer (256 blocks prior the last block and the last block itself). <p>Normally last block is <i>number of disk blocks minus one</i>, but for Multisession UDF optical discs when reading different session than the last one (specified by <b>--startblock</b>) it is the block location where the specified session ends.</p> <p>If omitted, <b>udflabel</b> for optical disc tried to detect the last recorded block with fallback to the last block of device or disk file image.</p> <p>For accessing some previous session of Multisession UDF optical disc, it is required to specify correct value for both <b>--startblock</b> and <b>--lastblock</b> options.</p> <p>(Option available since udflabel 2.3)</p>  </dd> 
<dt><b>--vatblock=</b><i> vat-block </i></dt> 
<dd>Specify the block location of the Virtual Allocation Table. Virtual Allocation Table is present only on UDF disks with Virtual Partition Map and must be at the last written/recorded disk block. <p>If omitted, <b>udflabel</b> for optical disc tries to detect the last recorded block with fallback to the last block of block device or disk file image or block specified by <b>--lastblock</b>. In most cases, this fallback does not have to work and for disk file images with Virtual Allocation Table it is necessary to specify the correct location.</p> <p>Virtual Allocation Table contains Logical Volume Identifier (UDF Label).</p>  </dd> 
<dt><b>--force</b></dt> 
<dd>Force updating UDF disks without write support or write protected UDF disks. Some UDF disks may have set write protect flag. Some media, like CD-ROM, DVD-ROM or BD-ROM are read-only. Other media, like CD-RW or DVD-RW, are write-once. UDF is designed also for such media where updating Label or Identifiers is not possible. But in some rare cases, it could make sense to try and overwrite the existing Label or Identifiers also for UDF filesystem which has Access Type either Read-Only or Recordable (Write-Once). This is possible only if underlying media supports overwriting. E.g. UDF image of CD-ROM stored on hard disk or Read-Only UDF image burned to DVD-RAM or BD-RE discs. Option <b>--force</b> ignores UDF Access Type and treats it as Overwritable. Also it ignores UDF <i>SoftWriteProtect</i> and <i>HardWriteProtected</i> flags.  </dd> 
<dt><b>-n,--no-write</b></dt> 
<dd>Not really, do not write to <i>device</i>. Just simulate and display what would happen with <i>device</i>. Useful for determining which UDF blocks would be overwritten.  </dd>
</dl> <h3>IDENTIFIER OPTIONS</h3>
<dl> 
<dt><b>-u,--uuid=</b><i> uuid </i></dt> 
<dd>Specify the UDF uuid. Must be exactly 16 hexadecimal lowercase digits and is used for first 16 characters of <b>--fullvsid</b> option. Special value <i>random</i> generates new uuid from local time and a random number. See section <b>UDF LABEL AND UUID</b>.  </dd> 
<dt><b>--lvid=</b><i> new-logical-volume-identifier </i></dt> 
<dd>Specify the new Logical Volume Identifier.  </dd> 
<dt><b>--vid=</b><i> new-volume-identifier </i></dt> 
<dd>Specify the new Volume Identifier.  </dd> 
<dt><b>--vsid=</b><i> new-volume-set-identifier </i></dt> 
<dd>Specify the new 17.–127. character of Volume Set Identifier. See section <b>UDF LABEL AND UUID</b>.  </dd> 
<dt><b>--fsid=</b><i> new-file-set-identifier </i></dt> 
<dd>Specify the new File Set Identifier.  </dd> 
<dt><b>--fullvsid=</b><i> new-full-volume-set-identifier </i></dt> 
<dd>Specify the new Volume Set identifier. Overwrite previous <b>--uuid</b> and <b>--vsid</b> options. See section <b>UDF LABEL AND UUID</b>.  </dd> 
<dt><b>--owner=</b><i> new-owner-name </i></dt> 
<dd>Specify the new Owner name, person who created the medium or filesystem. It is stored in UDF Logical Volume Info1, part of UDF Implementation Use Volume Descriptor. (Option available since udflabel 2.3)  </dd> 
<dt><b>--organization=</b><i> new-organization-name </i></dt> 
<dd>Specify the new Organization name responsible for creating the medium or filesystem. It is stored in UDF Logical Volume Info2, part of UDF Implementation Use Volume Descriptor. (Option available since udflabel 2.3)  </dd> 
<dt><b>--contact=</b><i> new-contact-information </i></dt> 
<dd>Specify the new Contact information for the medium or filesystem. It is stored in UDF Logical Volume Info3, part of UDF Implementation Use Volume Descriptor. (Option available since udflabel 2.3)  </dd> 
<dt><b>--appid=</b><i> new-application-identifier </i></dt> 
<dd>Specify the new Application Identifier which identifies application that created medium or filesystem. It is stored in UDF Primary Volume Descriptor. This identifier can be empty or must start with <i>*</i> and contain only 7bit ASCII characters. (Option available since udflabel 2.3)  </dd> 
<dt><b>--impid=</b><i> new-developer-identifier </i></dt> 
<dd>Specify the new Developer Identifier for Implementation Identifier. It is unique identification of the implementation which created medium or filesystem. It is stored in UDF Primary Volume Descriptor. This identifier must start with <i>*</i> and contain only 7bit ASCII characters. (Option available since udflabel 2.3)  </dd>
</dl> <h3>ENCODING OPTIONS</h3>
<dl> 
<dt><b>--locale</b></dt> 
<dd>Treat identifier string options as strings encoded according to current locale settings (default). Must be specified as the first argument.  </dd> 
<dt><b>--u8</b></dt> 
<dd>Treat identifier string options as strings encoded in 8-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to Latin1 (ISO-8859-1). Must be specified as first argument.  </dd> 
<dt><b>--u16</b></dt> 
<dd>Treat identifier string options as strings encoded in 16-bit OSTA Compressed Unicode format without leading Compression ID byte, which is equivalent to UTF-16BE. Note that it is not possible to include zero byte in command line options, therefore any character which has at least one zero byte cannot be supplied (this applies to all Latin1 characters). Must be specified as the first argument.  </dd> 
<dt><b>--utf8</b></dt> 
<dd>Treat identifier string options as strings encoded in UTF-8. Must be specified as the first argument.  </dd>
</dl> <h2>UDF LABEL AND UUID</h2>
<p>UDF specification does not say anything about a disk label but it describes that UDF Logical Volume Identifier is an extremely important field for media identification in a jukebox as that field is displayed to the user. And based on this statement it is a common practice for the majority of UDF implementations to use UDF Logical Volume Identifier as a UDF disk label.</p>
<p>UDF specification does not have a concept of disk UUID like other filesystems. But mandates that the first 16 characters of UDF Volume Set Identifier are unique, a non-fixed and a non-trivial value. Plus first eight characters are hexadecimal digits. Windows application <b>format.exe</b> and Mac OS X application <b>newfs_udf</b> are known to violates this requirement and set only the first 8 characters as unique (others are fixed). Since, there are still a lot of UDF implementations which use in the first 16 characters only hexadecimal digits and all compliant UDF implementations have hexadecimal digits in the first 8 characters, the following algorithm for generating stable UUID was informally chosen and now is used by udftools, util-linux, grub2 and other projects:</p>

<p>0. If Volume Set Identifier has less then 8 characters then stop with empty UUID
<br/>
1. Take the first 16 bytes from UTF-8 encoded string of Volume Set Identifier
<br/>
2. If all bytes are hexadecimal digits then use their lowercase form as UUID
<br/>
3. If first 8 bytes are not all hexadecimal digits then convert those 8 bytes to their hexadecimal representation (resulting in 16 bytes) and use as UUID
<br/>
4. Otherwise, compose UUID from two 8 byte parts:</p><p>1. part: Use the lowercase form of the first 8 bytes (which are hexadecimal digits)
<br/>
2. part: Convert next 4 bytes (9.–12. pos.) to their hexadecimal representation</p> <p>Which means that this generated UUID has always 16 hexadecimal lowercase digits. In most cases, this UUID matches case-insensitively the first 16 characters of UDF Volume Set Identifier and for all disks compliant to the UDF specification the first 8 bytes of UUID matches case-insensitively the first 8 characters of UDF Volume Set Identifier. In that algorithm was chosen UTF-8 encoding because it is the only commonly used Unicode transformation to bytes with fixed points in all hexadecimal digits.</p>
 <h2>EXIT STATUS</h2>
<p><b>udflabel</b> returns 0 if successful, non-zero if there are problems like block device does not contain UDF filesystem or updating failed.</p>
 <h2>LIMITATIONS</h2>
<p><b>udflabel</b> is not able to set new Label, Logical Volume Identifier and File Set Identifier for disks with Virtual Allocation Table (used by Write Once media).</p>
<p><b>udflabel</b> prior to version 2.3 was unable to handle Multisession UDF discs correctly. It always accessed only the first session (the oldest one) and not the last session (the most recent).</p>
<p><b>udflabel</b> prior to version 2.2 was unable to print and process Unicode strings with code points above U+FFFF correctly. When option <b>--utf8</b> was specified then input strings were limited to 3-byte UTF-8 sequences and when option <b>--u16</b> was specified then input strings were limited just to UCS-2BE strings (subset of UTF-16BE).</p>
<p><b>udflabel</b> prior to version 2.2 ignored UDF <i>SoftWriteProtect</i> and <i>HardWriteProtected</i> flags and overwritten such disks without any notice.</p>
<p><b>udflabel</b> prior to version 2.2 was not able to set a new Label, Logical Volume Identifier and File Set Identifier for disks with Metadata Partition (used by UDF revisions higher then 2.01).</p>
<p><b>udflabel</b> prior to version 2.1 was not able to read Label correctly if the disk had Virtual Allocation Table stored outside of Information Control Block.</p>
 <h2>AUTHOR</h2>
<pre>Pali Rohár &lt;pali.rohar@gmail.com&gt;</pre>
 <h2>AVAILABILITY</h2>
<p><b>udflabel</b> is part of the udftools package since version 2.0 and is available from https://github.com/pali/udftools/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkudffs/">mkudffs</a></b>(8), <b><a href="/docs/linux/man/8-pktsetup/">pktsetup</a></b>(8), <b><a href="/docs/linux/man/1-cdrwtool/">cdrwtool</a></b>(1), <b>udfinfo</b>(1), <b><a href="/docs/linux/man/1-wrudf/">wrudf</a></b>(1)</p>
