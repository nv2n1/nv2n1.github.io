---

title: "wimlib-imagex-apply(1)"
name: "wimlib-imagex-apply"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-apply/"
description: "wimapply – Apply a WIM image"
---

<p>wimapply – Apply a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimapply WIMFILE [IMAGE] TARGET [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimapply</b>, or equivalently <b>wimlib-imagex apply</b>, extracts (&quot;applies&quot;) an image, or all images, from the Windows Imaging (WIM) archive <i>WIMFILE</i>.</p>
<p><i>IMAGE</i> specifies the image in <i>WIMFILE</i> to extract. It may be the 1-based index of an image, the name of an image, or the keyword &quot;all&quot; to specify all images. It may be omitted if <i>WIMFILE</i> contains only one image. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p>
<p><i>TARGET</i> specifies where to extract the image(s) to. If <i>TARGET</i> is a directory, then the image(s) will be extracted to that directory as per <b>DIRECTORY EXTRACTION (UNIX)</b> or <b>DIRECTORY EXTRACTION (WINDOWS)</b>. If <i>TARGET</i> does not exist, then a directory will be created there first. Alternatively, if <i>TARGET</i> specifies a UNIX block device, then the image will be extracted to it as described in <b>NTFS VOLUME EXTRACTION (UNIX)</b>.</p>
<p>Note that <b>wimapply</b> is designed to extract, or &quot;apply&quot;, full WIM images. If you instead want to extract only certain files or directories from a WIM image, use <b>wimextract</b>(1) instead.</p>
<p>If <i>IMAGE</i> is &quot;all&quot;, then all images in <i>WIMFILE</i> will be extracted into subdirectories of <i>TARGET</i> named after the images, falling back to the image index when an image has no name or an unusual name. This is not yet supported in <b>NTFS VOLUME EXTRACTION (UNIX)</b> mode.</p>
<p>If <i>WIMFILE</i> is &quot;-&quot;, then the WIM is read from standard input rather than from disk. See <b>PIPABLE WIMS</b> for more information.</p> <h2>DIRECTORY EXTRACTION (UNIX)</h2>
<p>On UNIX-like systems, a WIM image may be extracted to a directory. This mode has the limitation that NTFS or Windows-specific metadata will not be extracted. Although some concepts such as hard links, symbolic links, last access timestamps, and last modification timestamps will be translated to their UNIX equivalents, other metadata will be lost (with warnings given). Notably, the following types of metadata will <i>not</i> be extracted in this mode:</p>
<dl> 
<dt>•</dt> 
<dd>Windows file attribute flags</dd> 
<dt>•</dt> 
<dd>Windows security descriptors (e.g. file owners and DACLs)</dd> 
<dt>•</dt> 
<dd>File creation timestamps</dd> 
<dt>•</dt> 
<dd>Reparse points other than symbolic links and junction points</dd> 
<dt>•</dt> 
<dd>Named data streams</dd> 
<dt>•</dt> 
<dd>Short filenames (also known as 8.3 names or DOS names).</dd> 
<dt>•</dt> 
<dd>Object IDs</dd>
</dl>
<p>These same limitations apply to <b>wimextract</b>. As such, this mode is most useful in situations where NTFS or Windows-specific metadata is unimportant, e.g. when wanting to extract specific files, or when doing file archiving only on UNIX-like systems, possibly in combination with <b>--unix-data</b>. When Windows-specific metadata is important, then either the <b>NTFS VOLUME</b> <b>EXTRACTION (UNIX)</b> mode should be used, or the Windows version of wimlib should be used (see <b>DIRECTORY EXTRACTION (WINDOWS)</b>).</p> <h2>NTFS VOLUME EXTRACTION (UNIX)</h2>
<p>On UNIX-like systems, <i>TARGET</i> may also be specified as a block device (e.g. /dev/sda3) containing an unmounted NTFS volume. In this mode, <b>wimapply</b> uses libntfs-3g to apply the specified WIM image to the root directory of the NTFS volume. The target volume should be empty, e.g. newly created by <b><a href="/docs/linux/man/8-mkntfs/">mkntfs</a></b>(8). In this mode, NTFS-specific and Windows-specific data and metadata will be extracted, including the following:</p>
<dl> 
<dt>•</dt> 
<dd>All data streams of all files except encrypted files, including the unnamed data stream as well as all named data streams.</dd> 
<dt>•</dt> 
<dd>Reparse points, including symbolic links, junction points, and other reparse points.</dd> 
<dt>•</dt> 
<dd>File and directory creation, access, and modification timestamps, using the native NTFS resolution of 100 nanoseconds.</dd> 
<dt>•</dt> 
<dd>Windows security descriptors, including all components (owner, group, DACL, and SACL).</dd> 
<dt>•</dt> 
<dd>Windows file attribute flags</dd> 
<dt>•</dt> 
<dd>All names of all files, including names in the Win32 namespace, DOS namespace, Win32+DOS namespace, and POSIX namespace. This includes hard links.</dd> 
<dt>•</dt> 
<dd>Object IDs.</dd>
</dl>
<p>However, encrypted files will not be extracted.</p>
<p>Restoring extended attributes (EAs) is also not yet supported in this mode.</p>
<p>Regardless, since almost all information from the WIM image is restored in this mode, it is possible (and fully supported) to restore an image of an actual Windows installation using <b>wimapply</b> on a UNIX-like system as an alternative to using <b>wimapply</b> or DISM on Windows. In the <b>EXAMPLES</b> section below, there is an example of applying an image from an &quot;install.wim&quot; file as may be found in the Windows installation media.</p>
<p>Note that to actually boot Windows (Vista or later) from an applied &quot;install.wim&quot; image, you also need to mark the partition as &quot;bootable&quot; and set up various boot files, such as \BOOTMGR and \BOOT\BCD. The latter task is most easily accomplished by running bcdboot.exe from a live Windows system such as Windows PE, but there are other options as well.</p>
<p>Finally, note that this mode uses libntfs-3g directly, without going through the <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8) driver. Hence, there is no special support for applying a WIM image to a directory on which an NTFS filesystem has been mounted using <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8); you have to unmount it first. There is also no support for applying a WIM image to some subdirectory of the NTFS volume; you can only apply to the root directory.</p> <h2>DIRECTORY EXTRACTION (WINDOWS)</h2>
<p>On Windows, <b>wimapply</b> (and <b>wimextract</b>) natively support NTFS and Windows-specific metadata. For best results, the target directory should be located on an NTFS volume and the program should be run with Administrator privileges; however, non-NTFS filesystems and running without Administrator privileges are also supported, subject to limitations.</p>
<p>On Windows, <b>wimapply</b> tries to extract as much data and metadata as possible, including:</p>
<dl> 
<dt>•</dt> 
<dd>All data streams of all files. This includes the default file contents, as well as named data streams if supported by the target volume.</dd> 
<dt>•</dt> 
<dd>Reparse points, including symbolic links, junction points, and other reparse points, if supported by the target volume. Restoring symlinks requires Administrator privileges. Also see <b>--rpfix</b> and <b>--norpfix</b> for details on how absolute symbolic links and junctions are extracted.</dd> 
<dt>•</dt> 
<dd>File and directory creation, access, and modification timestamps, to the highest resolution supported by the target volume.</dd> 
<dt>•</dt> 
<dd>Security descriptors, if supported by the filesystem and <b>--no-acls</b> is not specified. Note that this, in general, requires Administrator privileges, and may be only partially successful if the program is run without Administrator privileges (see <b>--strict-acls</b>).</dd> 
<dt>•</dt> 
<dd>File attribute flags, including hidden, compressed, encrypted, sparse, etc, when supported by the filesystem.</dd> 
<dt>•</dt> 
<dd>Short filenames (also known as 8.3 names or DOS names).</dd> 
<dt>•</dt> 
<dd>Hard links, if supported by the target filesystem.</dd> 
<dt>•</dt> 
<dd>Object IDs, if supported by the target filesystem.</dd> 
<dt>•</dt> 
<dd>Extended attributes (EAs), if supported by the target filesystem.</dd>
</dl>
<p>Additional notes about extracting files on Windows:</p>
<dl> 
<dt>•</dt> 
<dd><b>wimapply</b> will issue warnings if unable to extract the exact metadata and data of the WIM image due to limitations of the target filesystem.</dd> 
<dt>•</dt> 
<dd>Since encrypted files (with FILE_ATTRIBUTE_ENCRYPTED) are not stored in plaintext in the WIM image, <b>wimapply</b> cannot restore encrypted files to filesystems not supporting encryption. Therefore, on such filesystems, encrypted files will not be extracted. Furthermore, even if encrypted files are restored to a filesystem that supports encryption, they will only be decryptable if the decryption key is available.</dd> 
<dt>•</dt> 
<dd>Files with names that cannot be represented on Windows will not be extracted by default; see <b>--include-invalid-names</b>.</dd> 
<dt>•</dt> 
<dd>Files with full paths over 260 characters (the so-called MAX_PATH) will be extracted, but beware that such files will be inaccessible to most Windows software and may not be able to be deleted easily.</dd> 
<dt>•</dt> 
<dd>On Windows, unless the <b>--no-acls</b> option is specified, wimlib will attempt to restore files' security descriptors exactly as they are provided in the WIM image. Beware that typical Windows installations contain files whose security descriptors do not allow the Administrator to delete them. Therefore, such files will not be able to be deleted, or in some cases even read, after extracting, unless processed with a specialized program that knows to acquire the SE_RESTORE_NAME and/or SE_BACKUP_NAME privileges which allow overriding access control lists. This is not a bug in wimlib, which works as designed to correctly restore the data that was archived, but rather a problem with the access rights Windows uses on certain files. But if you just want the file data and don't care about security descriptors, use <b>--no-acls</b> to skip restoring all security descriptors.</dd> 
<dt>•</dt> 
<dd>A similar caveat to the above applies to file attributes such as Readonly, Hidden, and System. By design, on Windows wimlib will restore such file attributes; therefore, extracted files may have those attributes. If this is not what you want, use the <b>--no-attributes</b> option.</dd>
</dl> <h2>SPLIT WIMS</h2>
<p>You may use <b>wimapply</b> to apply images from a split WIM, or <b>wimextract</b> to extract files from a split WIM. The <i>WIMFILE</i> argument must specify the first part of the split WIM, while the additional parts of the split WIM must be specified in one or more <b>--ref</b>=&quot;<i>GLOB</i>&quot; options. Since globbing is built into the <b>--ref</b> option, typically only one <b>--ref</b> option is necessary. For example, the names for the split WIM parts usually go something like:</p> 
<pre>mywim.swm
mywim2.swm
mywim3.swm
mywim4.swm
mywim5.swm</pre> 
<p>To apply the first image of this split WIM to the directory &quot;dir&quot;, run:</p>

<p>wimapply mywim.swm 1 dir --ref=&quot;mywim*.swm&quot;</p> <h2>PIPABLE WIMS</h2>
<p><b>wimapply</b> also supports applying a WIM from a nonseekable file, such as a pipe, provided that the WIM was captured in the wimlib-specific pipable format using <b>--pipable</b> (see <b>wimcapture</b>(1)). To use standard input as the WIM, specify &quot;-&quot; as <i>WIMFILE</i>. A possible use of this feature is to apply a WIM image being streamed from the network. For example, to apply the first image from a WIM file available on a HTTP server to an NTFS volume on /dev/sda1, run something like:</p>

<p>wget -O - https://myserver/mywim.wim | wimapply - 1 /dev/sda1</p>
<p>Pipable WIMs may also be split into multiple parts, just like normal WIMs. To apply a split pipable WIM from a pipe, the parts must be concatenated and all written to the pipe. The first part must be sent first, but the remaining parts may be sent in any order.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before applying the image, verify the integrity of <i>WIMFILE</i> if it has extra integrity information.</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. See <b>SPLIT_WIMS</b>. This option can be specified multiple times. Note: <i>GLOB</i> is listed in quotes because it is interpreted by <b>wimapply</b> and may need to be quoted to protect against shell expansion.</dd> 
<dt><b>--rpfix</b>, <b>--norpfix</b></dt> 
<dd>Set whether to fix targets of absolute symbolic links (reparse points in Windows terminology) or not. When enabled (<b>--rpfix</b>), extracted absolute symbolic links that are marked in the WIM image as being fixed are assumed to have absolute targets relative to the image root, and therefore <b>wimapply</b> prepends the absolute path to the extraction target directory to their targets. The intention is that you can apply an image containing absolute symbolic links and still have them be valid after it has been applied to any location.</dd>
<dd>The default behavior is <b>--rpfix</b> if any images in <i>WIMFILE</i> have been captured with reparse-point fixups done. Otherwise, it is <b>--norpfix</b>.</dd> 
 
<dd>Reparse point fixups are never done in the NTFS volume extraction mode on UNIX-like systems.</dd></dl>
<dl> 
<dt><b>--unix-data</b></dt> 
<dd>(UNIX-like systems only) Restore UNIX-specific metadata and special files that were captured by <b>wimcapture</b> with the <b>--unix-data</b> option. This includes: standard UNIX file permissions (owner, group, and mode); device nodes, named pipes, and sockets; and extended attributes (Linux-only).</dd> 
<dt><b>--no-acls</b></dt> 
<dd>Do not restore security descriptors on extracted files and directories.</dd> 
<dt><b>--strict-acls</b></dt> 
<dd>Fail immediately if the full security descriptor of any file or directory cannot be set exactly as specified in the WIM file. If this option is not specified, when <b>wimapply</b> on Windows does not have permission to set a security descriptor on an extracted file, it falls back to setting it only partially (e.g. with SACL omitted), and in the worst case omits it entirely. However, this should only be a problem when running <b>wimapply</b> without Administrator rights. Also, on UNIX-like systems, this flag can also be combined with <b>--unix-data</b> to cause <b>wimapply</b> to issue an error if UNIX permissions are unable to be applied to an extracted file.</dd> 
<dt><b>--no-attributes</b></dt> 
<dd>Do not restore Windows file attributes such as readonly, hidden, etc.</dd> 
<dt><b>--include-invalid-names</b></dt> 
<dd>Extract files and directories with invalid names by replacing characters and appending a suffix rather than ignoring them. Exactly what is considered an &quot;invalid&quot; name is platform-dependent.</dd>
<dd>On POSIX-compliant systems, filenames are case-sensitive and may contain any byte except '\0' and ´/', so on a POSIX-compliant system this option will only have an effect in the unlikely case that the WIM image for some reason has a filename containing one of these characters.</dd> 
 
<dd>On Windows, filenames are case-insensitive(*), cannot include control characters, and cannot include the characters '/', ´\0', '\', ':', '*', '?', ´&quot;', '&lt;', '&gt;', or '|'. Ordinarily, files in WIM images should meet these conditions as well. However, it is not guaranteed, and in particular a WIM image captured with <b>wimcapture</b> on a POSIX-compliant system could contain such files. By default, invalid names will be ignored, and if there are multiple names differing only in case, one will be chosen to extract arbitrarily; however, with <b>--include-invalid-names</b>, all names will be sanitized and extracted in some form.</dd> 
 
<dd>(*) Unless the ObCaseInsensitive setting has been set to 0 in the Windows registry, in which case certain software, including the Windows version of <b>wimapply</b>, will honor case-sensitive filenames on NTFS and other compatible filesystems.</dd></dl>
<dl> 
<dt><b>--wimboot</b></dt> 
<dd>Windows only: Instead of extracting the files themselves, extract &quot;pointer files&quot; back to the WIM archive(s). This can result in significant space savings. However, it comes at several potential costs, such as not being able to delete the WIM archive(s) and possibly having slower access to files. See Microsoft's documentation for &quot;WIMBoot&quot; for more information.</dd>
<dd>If it exists, the [PrepopulateList] section of the file \Windows\System32\WimBootCompress.ini in the WIM image will be read. Files matching any of these patterns will be extracted normally, not as WIMBoot &quot;pointer files&quot;. This is helpful for certain files that Windows needs to read early in the boot process.</dd> 
 
<dd>This option only works when the program is run as an Administrator and the target volume is NTFS or another filesystem that supports reparse points.</dd> 
 
<dd>In addition, this option works best when running on Windows 8.1 Update 1 or later, since that is the first version of Windows that contains the Windows Overlay Filesystem filter driver (&quot;WOF&quot;). If the WOF driver is detected, wimlib will create the WIMBoot &quot;pointer files&quot; using documented ioctls provided by WOF.</dd> 
 
<dd>Otherwise, if the WOF driver is not detected, wimlib will create the reparse points and edit the file &quot;\System Volume Information\WimOverlay.dat&quot; on the target volume manually. This is potentially subject to problems, since although the code works in certain tested cases, neither of these data formats is actually documented by Microsoft. Before overwriting this file, wimlib will save the previous version in &quot;\System Volume Information\WimOverlay.wimlib_backup&quot;, which you potentially could restore if you needed to.</dd> 
 
<dd>You actually can still do a <b>--wimboot</b> extraction even if the WIM image is not marked as &quot;WIMBoot-compatible&quot;. This option causes the extracted files to be set as &quot;externally backed&quot; by the WIM file. Microsoft's driver which implements this &quot;external backing&quot; functionality seemingly does not care whether the image(s) in the WIM are really marked as WIMBoot-compatible. Therefore, the &quot;WIMBoot-compatible&quot; tag (&lt;WIMBOOT&gt; in the XML data) seems to be a marker for intent only. In addition, the Microsoft driver can externally back files from WIM files that use XPRESS chunks of size 8192, 16384, and 32768, or LZX chunks of size 32768, in addition to the default XPRESS chunks of size 4096 that are created when <b>wimcapture</b> is run with the <b>--wimboot</b> option.</dd></dl>
<dl> 
<dt><b>--compact</b>=<i>FORMAT</i></dt> 
<dd>Windows-only: compress the extracted files using System Compression, when possible. This only works on either Windows 10 or later, or on an older Windows to which Microsoft's wofadk.sys driver has been added. Several different compression formats may be used with System Compression, and one must be specified as <i>FORMAT</i>. The choices are: xpress4k, xpress8k, xpress16k, and lzx.</dd>
<dd>Exclusions are handled in the same way as with the <b>--wimboot</b> option. That is: if it exists, the [PrepopulateList] section of the file \Windows\System32\WimBootCompress.ini in the WIM image will be read, and files matching any of the patterns in this section will not be compressed. In addition, wimlib has a hardcoded list of files for which it knows, for compatibility with the Windows bootloader, to override the requested compression format.</dd></dl>
<dl> 
<dt><b>--recover-data</b></dt> 
<dd>If a file is corrupted (its stored hash doesn't match its actual hash, or some parts of it can't be decompressed), extract the corrupted file anyway with a warning, rather than aborting with an error. This may be useful to recover data if a WIM archive was corrupted. Note that recovering data is not guaranteed to succeed, as it depends on the type of corruption that occurred.</dd>
</dl> <h2>NOTES</h2>
<p><i>Data integrity</i>: WIM files include checksums of file data. To detect accidental (non-malicious) data corruption, wimlib calculates the checksum of every file it extracts and issues an error if it does not have the expected value, unless the <b>--recover-data</b> option is given. (This default behavior seems equivalent to the <b>/verify</b> option of ImageX.) In addition, a WIM file can include an integrity table (extra checksums) over the raw data of the entire WIM file. For performance reasons wimlib does not check the integrity table by default, but the <b>--check</b> option can be passed to make it do so.</p>
<p><i>ESD files</i>: wimlib can extract files from solid-compressed WIMs, or &quot;ESD&quot; (.esd) files, just like from normal WIM (.wim) files. However, Microsoft sometimes distributes ESD files with encrypted segments; wimlib cannot extract such files until they are first decrypted.</p>
<p><i>Security</i>: wimlib has been carefully written to validate all input and is believed to be secure against some types of attacks which often plague other file archiving programs, e.g. directory traversal attacks (which, as it happens, Microsoft's WIM software is vulnerable to). Important parts of wimlib, e.g. the decompressors, have also been fuzz tested. However, wimlib is not currently designed to protect against some types of denial-of-service (DOS) attacks, e.g. memory exhaustion or &quot;zip bombs&quot;.</p> <h2>EXAMPLES</h2>
<p>Extract the first image from the Windows PE WIM on the Windows installation media to the directory &quot;boot&quot;:</p> <p>wimapply /mnt/windows/sources/boot.wim 1 boot</p> <p>On Windows, apply an image of an entire volume, for example from &quot;install.wim&quot; which can be found on the Windows installation media:</p> <p>wimapply install.wim 1 E:\</p> <p>Same as above, but running on a UNIX-like system where the corresponding partition is /dev/sda2:</p> <p>wimapply install.wim 1 /dev/sda2</p> <p>Note that before running either of the above commands, an NTFS filesystem may need to be created on the partition, for example with format.exe on Windows or <b><a href="/docs/linux/man/8-mkntfs/">mkntfs</a></b>(8) on UNIX-like systems. For example, on UNIX you might run:</p> <p>mkntfs /dev/sda2 &amp;&amp; wimapply install.wim 1 /dev/sda2</p> <p>(Of course don't do that if you don't want to destroy all existing data on the partition!)</p>
<p>See <b>SPLIT WIMS</b> and <b>PIPABLE WIMS</b> for examples of applying split and pipable WIMs, respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimcapture</b>(1) <b>wimextract</b>(1) <b>wiminfo</b>(1)</p>
