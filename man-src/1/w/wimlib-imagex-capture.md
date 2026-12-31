---

title: "wimlib-imagex-capture(1)"
name: "wimlib-imagex-capture"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-capture/"
description: "wimcapture, wimappend – Capture or append a WIM image"
---

<p>wimcapture, wimappend – Capture or append a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimcapture SOURCE WIMFILE [IMAGE_NAME [IMAGE_DESC]] [OPTION...]
wimappend SOURCE WIMFILE [IMAGE_NAME [IMAGE_DESC]] [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wimcapture</b> (equivalently: <b>wimlib-imagex capture</b>) and <b>wimappend</b> (equivalently: <b>wimlib-imagex append</b>) commands create (&quot;capture&quot;) a new Windows Imaging (WIM) image. <b>wimcapture</b> creates a new WIM archive <i>WIMFILE</i> to contain the new image, while <b>wimappend</b> adds the image to the existing WIM archive <i>WIMFILE</i> (or with <b>--create</b>, creating it if needed).</p>
<p><i>SOURCE</i> specifies the location of the files from which to create the WIM image. If <i>SOURCE</i> is a directory or a symbolic link pointing to a directory, then the image is captured from that directory as per <b>DIRECTORY</b> <b>CAPTURE (UNIX)</b> or <b>DIRECTORY CAPTURE (WINDOWS)</b>. Alternatively, if <b>--source-list</b> is specified, then <i>SOURCE</i> is interpreted as a file containing a list of files and directories to include in the image. Still alternatively, if <i>SOURCE</i> is a UNIX block device, then an image is captured from the NTFS volume on it as per <b>NTFS VOLUME CAPTURE (UNIX)</b>.</p>
<p><i>IMAGE_NAME</i> and <i>IMAGE_DESC</i> specify the name and description to give the new image. If <i>IMAGE_NAME</i> is unspecified, it defaults to the filename component of <i>SOURCE</i>, appending a unique suffix if needed. Otherwise, <i>IMAGE_NAME</i> must be either a name not already used by an image in <i>WIMFILE</i>, or the empty string to create an unnamed image. If <i>IMAGE_DESC</i> is unspecified then the new image is given no description.</p>
<p>If <i>WIMFILE</i> is specified as &quot;-&quot;, then the <b>--pipable</b> option is assumed and a pipable WIM is written to standard output (this is a wimlib extension).</p> <h2>DIRECTORY CAPTURE (UNIX)</h2>
<p>On UNIX-like systems, if <i>SOURCE</i> specifies a directory or a symbolic link to a directory, then the WIM image will be captured from that directory. The directory can be on any type of filesystem, and mountpoints are followed. In this mode, the following types of information are captured:</p>
<dl> 
<dt>•</dt> 
<dd>Directories and regular files, and the contents of regular files</dd> 
<dt>•</dt> 
<dd>Hard links</dd> 
<dt>•</dt> 
<dd>Symbolic links (translated losslessly to Windows reparse points)</dd> 
<dt>•</dt> 
<dd>Last modification times (mtime) and last access times (atime) with 100 nanosecond granularity</dd> 
<dt>•</dt> 
<dd>Files that appear to be sparse will be flagged as such, but their full data will still be stored, subject to the usual compression.</dd> 
<dt>•</dt> 
<dd>With <b>--unix-data</b>: standard UNIX file permissions (owner, group, and mode)</dd> 
<dt>•</dt> 
<dd>With <b>--unix-data</b>: device nodes, named pipes, and sockets</dd> 
<dt>•</dt> 
<dd>With <b>--unix-data</b>: extended attributes (Linux only)</dd>
</dl>
<p>There is no support for storing last status change times (ctimes), or hard link information for symlinks (each symlink will be stored as a separate file). Also, filenames and symlink targets which are not valid UTF-8 with the addition of surrogate codepoints are unsupported. Note that if you have a filesystem containing filenames in another multibyte encoding, such as ISO-8859-1, and you wish to archive it with wimlib, you may be able to mount it with an option which causes its filenames to be presented as UTF-8.</p> <h2>NTFS VOLUME CAPTURE (UNIX)</h2>
<p>On UNIX-like systems, <i>SOURCE</i> may also be specified as a block device (e.g. /dev/sda3) containing an unmounted NTFS volume. In this mode, <b>wimcapture</b> uses libntfs-3g to capture a WIM image from root directory of the NTFS volume. In this mode, as much data and metadata as possible is captured, including NTFS-specific and Windows-specific metadata:</p>
<dl> 
<dt>•</dt> 
<dd>All data streams of all unencrypted files, including the unnamed data stream as well as all named data streams.</dd> 
<dt>•</dt> 
<dd>Reparse points. See <b>REPARSE POINTS AND SYMLINKS</b> for details.</dd> 
<dt>•</dt> 
<dd>File and directory creation, access, and modification timestamps, using the native NTFS resolution of 100 nanoseconds.</dd> 
<dt>•</dt> 
<dd>Windows security descriptors, including all components (owner, group, DACL, and SACL).</dd> 
<dt>•</dt> 
<dd>DOS/Windows file attribute flags.</dd> 
<dt>•</dt> 
<dd>All names of all files, including names in the Win32 namespace, DOS namespace, Win32+DOS namespace, and POSIX namespace. This includes hard links.</dd> 
<dt>•</dt> 
<dd>Object IDs.</dd>
</dl>
<p>However, the main limitations of this mode are:</p>
<dl> 
<dt>•</dt> 
<dd>Encrypted files are excluded.</dd> 
<dt>•</dt> 
<dd>Extended attributes (EAs) are not stored yet.</dd> 
<dt>•</dt> 
<dd>Sparse files will be flagged as such, but their full data will still be stored, subject to the usual compression.</dd> 
<dt>•</dt> 
<dd>Some types of reparse points are transparently dereferenced by Windows but not by NTFS-3G. See <b>REPARSE POINTS AND SYMLINKS</b>.</dd>
</dl>
<p>Note that this mode uses libntfs-3g directly, without going through the <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8) driver. Hence, there is no special support for capturing a WIM image from a directory on which an NTFS filesystem has been mounted using <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8); you have to unmount it first. There is also no support for capturing a subdirectory of the NTFS volume; you can only capture the full volume.</p> <h2>DIRECTORY CAPTURE (WINDOWS)</h2>
<p>On Windows, <b>wimcapture</b> and <b>wimappend</b> natively support Windows-specific and NTFS-specific data. They therefore act similarly to the corresponding commands of Microsoft's ImageX or DISM. For best results, the directory being captured should be on an NTFS volume and the program should be run with Administrator privileges; however, non-NTFS filesystems and running without Administrator privileges are also supported, subject to limitations.</p>
<p>On Windows, <b>wimcapture</b> and <b>wimappend</b> try to capture as much data and metadata as possible, including:</p>
<dl> 
<dt>•</dt> 
<dd>All data streams of all files.</dd> 
<dt>•</dt> 
<dd>Reparse points, if supported by the source filesystem. See <b>REPARSE POINTS</b> <b>AND SYMLINKS</b> for details.</dd> 
<dt>•</dt> 
<dd>File and directory creation, access, and modification timestamps. These are stored with Windows' native timestamp resolution of 100 nanoseconds.</dd> 
<dt>•</dt> 
<dd>Security descriptors, if supported by the source filesystem and <b>--no-acls</b> is not specified. Note: when not running as an Administrator, security descriptors may be only partially captured (see <b>--strict-acls</b>).</dd> 
<dt>•</dt> 
<dd>File attributes, including hidden, sparse, compressed, encrypted, etc. Encrypted files will be stored in encrypted form rather than in plain text. Transparently compressed files will be read as uncompressed and stored subject to the WIM's own compression. There is no special handling for storing sparse files, but they are likely to compress to a small size.</dd> 
<dt>•</dt> 
<dd>DOS names (8.3) names of files; however, the failure to read them is not considered an error condition.</dd> 
<dt>•</dt> 
<dd>Hard links, if supported by the source filesystem.</dd> 
<dt>•</dt> 
<dd>Object IDs, if supported by the source filesystem.</dd> 
<dt>•</dt> 
<dd>Extended attributes (EAs), if supported by the source filesystem.</dd>
</dl> <h2>REPARSE POINTS AND SYMLINKS</h2>
<p>A &quot;symbolic link&quot; (or &quot;symlink&quot;) is a special file which &quot;points to&quot; some other file or directory. On Windows, a &quot;reparse point&quot; is a generalization of a symlink which allows access to a file or directory to be redirected in a more complex way. Windows uses reparse points to implement symlinks and sometimes uses them for various other features as well. Normally, applications can choose whether they want to &quot;dereference&quot; reparse points and symlinks or not.</p>
<p>The default behavior of <b>wimcapture</b> is that reparse points and symlinks are <i>not</i> dereferenced, meaning that the reparse points or symlinks themselves are stored in the archive rather than the files or data they point to. There is a <b>--dereference</b> option, but it is currently only supported by the UNIX version of <b>wimcapture</b> on UNIX filesystems (it's not yet implemented for Windows filesystems).</p>
<p>Windows also treats certain types of reparse points specially. For example, Windows applications reading from deduplicated, WIM-backed, or system-compressed files always see the dereferenced data, even if they ask not to. Therefore, <b>wimcapture</b> on Windows will store these files dereferenced, not as reparse points. But <b>wimcapture</b> on UNIX in NTFS-3G mode cannot dereference these files and will store them as reparse points instead. This difference can be significant in certain situations, e.g. when capturing deduplicated files which, to be readable after extraction, require that the chunk store also be present.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--boot</b></dt> 
<dd>Mark the new image as the &quot;bootable&quot; image of the WIM. The &quot;bootable&quot; image is the image which the Windows bootloader will use when loading Windows PE from the WIM.</dd> 
<dt><b>--check</b></dt> 
<dd>Include extra integrity information in the resulting WIM. With <b>wimappend</b>, also check the integrity of the WIM before appending to it. Also verify the integrity of any WIMs specified by <b>--update-of</b> and/or <b>--delta-from</b>.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in the resulting WIM, i.e. like <b>--check</b> but don't do any verification beforehand.</dd> 
<dt><b>--compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>With <b>wimcapture</b>, use the specified compression format in the new WIM file. <i>TYPE</i> may be &quot;none&quot;, &quot;XPRESS&quot; (alias: &quot;fast&quot;), &quot;LZX&quot; (alias: &quot;maximum&quot;), or &quot;LZMS&quot; (alias: &quot;recovery&quot;). <i>TYPE</i> is matched case-insensitively. The default is &quot;LZX&quot;.</dd>
<dd>You can optionally also specify an integer compression <i>LEVEL</i>. The compression level specifies how hard the compression algorithm for the specified compression <i>TYPE</i> will work to compress the data. The values are scaled so that 20 is quick compression, 50 is medium compression, and 100 is high compression. However, you can choose any value and not just these particular values. The default is 50.</dd> 
 
<dd>This option only affects the compression type used in non-solid WIM resources. If you are creating a solid WIM (using the <b>--solid</b> option), then you probably want <b>--solid-compress</b> instead.</dd> 
 
<dd>Be careful if you choose LZMS compression. It is not compatible with wimlib before v1.6.0, WIMGAPI before Windows 8, DISM before Windows 8.1, and 7-Zip before v15.12. Also note that choosing LZMS compression does not automatically imply solid-mode compression, as it does with DISM. Use <b>--solid</b> if you want to create a solid WIM, or &quot;ESD file&quot;.</dd></dl>
<dl> 
<dt><b>--chunk-size</b>=<i>SIZE</i></dt> 
<dd>With <b>wimcapture</b>, use a compression chunk size of <i>SIZE</i> bytes. A larger compression chunk size results in a better compression ratio. wimlib supports different chunk sizes depending on the compression type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>XPRESS: 4K, 8K, 16K, 32K, 64K</dd> 
<dt>•</dt> 
<dd>LZX: 32K, 64K, 128K, 256K, 512K, 1M, 2M</dd> 
<dt>•</dt> 
<dd>LZMS: 32K, 64K, 128K, 256K, 512K, 1M, 2M, 4M, 8M, 16M, 32M, 64M, 128M, 256M, 512M, 1G</dd>
<dd>You can provide the full number (e.g. 32768), or you can use one of the K, M, or G suffixes. KiB, MiB, and GiB are also accepted.</dd> 
 
<dd>This option only affects the chunk size used in non-solid WIM resources. If you are creating a solid WIM (using the <b>--solid</b> option), then you probably want <b>--solid-chunk-size</b> instead.</dd> 
 
<dd>Use this option with caution if compatibility with Microsoft's WIM software is desired, since their software has limited support for non-default chunk sizes.</dd></dl>
<dl> 
<dt><b>--solid</b></dt> 
<dd>With <b>wimcapture</b>, create a &quot;solid&quot; WIM file that compresses files together rather than independently. This results in a significantly better compression ratio, but it comes at the cost of slow compression with very high memory usage, reduced compatibility, and slow random access to the resulting WIM file.</dd>
<dd>By default this enables solid LZMS compression, thereby creating a file equivalent to one created with DISM's <b>/compress</b>:<i>recovery</i> option. Such files are also called &quot;ESD files&quot; and were first supported by WIMGAPI in Windows 8, by DISM in Windows 8.1, and by 7-Zip 15.12.</dd></dl>
<dl> 
<dt><b>--solid-compress</b>=<i>TYPE</i>[:<i>LEVEL</i>]</dt> 
<dd>Like <b>--compress</b>, but set the compression type used in solid resources. The default is LZMS compression. This option only has an effect when <b>--solid</b> is also specified.</dd> 
<dt><b>--solid-chunk-size</b>=<i>SIZE</i></dt> 
<dd>Like <b>--chunk-size</b>, but set the chunk size used in solid resources. The default, assuming LZMS compression, is 64MiB (67108864); this requires about 640MiB of memory per thread. This option only has an effect when <b>--solid</b> is also specified. Note: Microsoft's WIM software is not compatible with LZMS chunk sizes larger than 64MiB.</dd> 
<dt><b>--threads</b>=<i>NUM_THREADS</i></dt> 
<dd>Number of threads to use for compressing data. Default: autodetect (number of available CPUs).</dd> 
<dt><b>--rebuild</b></dt> 
<dd>With <b>wimappend</b>, rebuild the entire WIM rather than appending the new data to the end of it. Rebuilding the WIM is slower, but will save some space that would otherwise be left as a hole in the WIM. Also see <b>wimoptimize</b>(1).</dd> 
<dt><b>--flags</b>=<i>EDITIONID</i></dt> 
<dd>Specify a string to use in the &lt;FLAGS&gt; element of the XML data for the new image.</dd> 
<dt><b>--image-property</b> <i>NAME</i>=<i>VALUE</i></dt> 
<dd>Assign an arbitrary property to the new image in the XML document of the WIM. <i>VALUE</i> is the string to set as the property value. <i>NAME</i> is the name of the image property, for example &quot;NAME&quot;, &quot;DESCRIPTION&quot;, or &quot;TOTALBYTES&quot;. The name can contain forward slashes to indicate a nested XML element; for example, &quot;WINDOWS/VERSION/BUILD&quot; indicates the BUILD element nested within the VERSION element nested within the WINDOWS element. A bracketed number can be used to indicate one of several identically-named elements; for example, &quot;WINDOWS/LANGUAGES/LANGUAGE[2]&quot; indicates the second &quot;LANGUAGE&quot; element nested within the &quot;WINDOWS/LANGUAGES&quot; element. When adding a list of elements in this way, they must be specified in sequential order. Note that element names are case-sensitive. This option may be specified multiple times.</dd> 
<dt><b>--dereference</b></dt> 
<dd>(UNIX-like systems only) Follow symbolic links and archive the files they point to, rather than archiving the links themselves.</dd> 
<dt><b>--config</b>=<i>FILE</i></dt> 
<dd>Specifies a configuration file (UTF-8 or UTF-16LE encoded; plain ASCII also works) for capturing the new image. The configuration file specifies files that are to be treated specially during the image capture.</dd>
<dd>The format of the configuration file is INI-style; that is, it is arranged in bracketed sections. Currently, the following sections are recognized:</dd></dl> <dl> 
<dt>•</dt> 
<dd>[ExclusionList] --- contains a list of path globs to exclude from capture. If a directory is matched, both the directory and its contents are excluded.</dd> 
<dt>•</dt> 
<dd>[ExclusionException] --- contains a list of path globs to include, even when the file or directory also matches a glob in [ExclusionList]. If a directory is matched, then all its contents are included as well. Files or directories <i>within</i> a directory excluded by [ExclusionList] may even be included using this, though currently it only works for absolute globs (those that begin with &quot;/&quot; or &quot;\&quot;); for example, &quot;/dir/file&quot; can be included while &quot;/dir&quot; can be excluded, but including simply &quot;file&quot; won't work in that case.</dd> 
<dt>•</dt> 
<dd>[PrepopulateList] --- this does not affect capture, but if the image is applied later with <b>--wimboot</b>, these are globs of files that shall be extracted normally, not as WIMBoot &quot;pointer files&quot;. If a directory is matched, all files and subdirectories are also matched recursively.</dd>
<dd>Path globs may contain the '*' and '?' meta-characters. Relative globs (e.g. *.mp3) match against a filename in any directory. Absolute globs (e.g. /dir/file), are treated as paths starting at the main directory being captured, or the root of the NTFS volume for NTFS volume capture mode. Do not use drive letters in the paths; they will be ignored. Path separators may be either forwards slashes or backwards slashes.</dd> 
 
<dd>Lines beginning with the '#' or ';' characters are treated as comments and ignored. Globs with whitespace in them need not be quoted; however, if they are, both double and single quotes are accepted.</dd> 
 
<dd>If this option is not specified the following default configuration file is used:</dd></dl> <pre>[ExclusionList]
\$ntfs.log
\hiberfil.sys
\pagefile.sys
\swapfile.sys
\System Volume Information
\RECYCLER
\$RECYCLE.BIN
\$Recycle.Bin
\Windows\CSC</pre> 
<dl> 
 
<dd>However, special behavior applies if <b>--wimboot</b> is also specified. By default, with <b>--wimboot</b> specified, the file Windows/System32/WimBootCompress.ini in the directory being captured will be used as the configuration file. However, this can be overridden using <b>--config</b>; and this also causes the specified configuration file to be saved in the WIM image as Windows/System32/WimBootCompress.ini, overriding any that may be present on the filesystem.</dd>
</dl>
<dl> 
<dt><b>--unix-data</b></dt> 
<dd>(UNIX-like systems only) Store UNIX-specific metadata and special files. This includes: standard UNIX file permissions (owner, group, and mode); device nodes, named pipes, and sockets; and extended attributes (Linux only). This information can later be restored by <b>wimapply</b> with the <b>--unix-data</b> option.</dd>
<dd>UNIX-specific information is ignored by Microsoft's WIM software and by the Windows version of wimlib.</dd></dl>
<dl> 
<dt><b>--no-acls</b></dt> 
<dd>Do not capture files' security descriptors.</dd> 
<dt><b>--strict-acls</b></dt> 
<dd>Fail immediately if the full security descriptor of any file cannot be read. On Windows, the default behavior without this option is to first try omitting the SACL from the security descriptor, then to try omitting the security descriptor entirely. The purpose of this is to capture as much data as possible without always requiring Administrator privileges. However, if you desire that all security descriptors be captured exactly, you may wish to provide this option, although the Administrator should have permission to read everything anyway.</dd> 
<dt><b>--rpfix</b>, <b>--norpfix</b></dt> 
<dd>Set whether to fix targets of absolute symbolic links (reparse points in Windows terminology) or not. When enabled (<b>--rpfix</b>), absolute symbolic links that point inside the directory tree being captured will be adjusted to be absolute relative to the root of the directory tree being captured. When disabled (<b>--norpfix</b>), absolute symbolic links will be captured exactly as is.</dd>
<dd>The default behavior of <b>wimcapture</b> is equivalent to <b>--rpfix</b>. The default behavior of <b>wimappend</b> is equivalent to <b>--rpfix</b> if reparse point fixups have previously been done on <i>WIMFILE</i>, otherwise <b>--norpfix</b>.</dd> 
 
<dd>In the case of a multi-source capture, (<b>--source-list</b> specified), passing <b>--norpfix</b> is recommended. Otherwise, reparse point fixups will be disabled on all capture sources destined for non-root locations in the WIM image, while capture sources destined for the WIM root will get the default behavior from the previous paragraph.</dd></dl>
<dl> 
<dt><b>--source-list</b></dt> 
<dd><b>wimcapture</b> and <b>wimappend</b> support creating a WIM image from multiple separate files or directories. When <b>--source-list</b> is specified, the <i>SOURCE</i> argument specifies the name of a text file, each line of which is either 1 or 2 whitespace separated file paths. The first file path, the source, specifies the path to a file or directory to capture into the WIM image. It may be either absolute or relative to the current working directory. The second file path, if provided, is the target and specifies the path in the WIM image that this file or directory will be saved as. Leading and trailing slashes in the target are ignored, except if it consists entirely of slashes (e.g. &quot;/&quot;), which indicates that the directory is to become the root of the WIM image. If omitted, the target string defaults to the same as the source string.</dd>
<dd>An example source list file is as follows:</dd></dl> <pre># Make the WIM image from the 'winpe' directory
winpe	/
# Send the 'overlay' directory to '/overlay' in the WIM image
overlay	/overlay
# Overlay a separate directory directly on the root of the WIM image.
/data/stuff	/</pre> 
<dl> 
 
<dd>Subdirectories in the WIM are created as needed. Multiple source directories may share the same target, which implies an overlay. In the event that this results a nondirectory file being added to the WIM image multiple times, the last version (as listed in the source list file) overrides any earlier version.</dd> 
 
<dd>File paths containing whitespace may be quoted with either single quotes or double quotes. Quotes may not be escaped.</dd> 
 
<dd>Lines consisting only of whitespace and lines beginning with '#' preceded by optional whitespace are ignored.</dd> 
 
<dd>As a special case, if <i>SOURCE</i> is &quot;-&quot;, the source list is read from standard input rather than an external file.</dd> 
 
<dd>The NTFS volume capture mode on UNIX-like systems cannot be used with <b>--source-list</b>, as only capturing a full NTFS volume is supported.</dd>
</dl>
<dl> 
<dt><b>--pipable</b></dt> 
<dd>With <b>wimcapture</b>, create a wimlib-specific &quot;pipable&quot; WIM which can be captured and applied fully sequentially. If <i>WIMFILE</i> is specified as &quot;-&quot;, then the pipable WIM is written directly to standard output; otherwise, it is written to disk as usual. The image in the pipable WIM can be later be applied with <b>wimapply</b>, either from disk or from standard input. A typical use of pipable WIMs might involve streaming the WIM image to a remote server when capturing it and/or streaming the WIM image from a remote server when applying it.</dd>
<dd>Generally, all the <b>wimlib-imagex</b> commands work on both pipable and non-pipable WIMs. <b>wimoptimize</b> and <b>wimexport</b> may also be used to convert between pipable WIMs and non-pipable WIMs. However, there are a few limitations of pipable WIMs:</dd></dl> <dl> 
<dt>•</dt> 
<dd>Pipable WIMs are a wimlib extension which are <i>not</i> compatible with Microsoft's WIM software or with other programs such as 7-Zip.</dd> 
<dt>•</dt> 
<dd>Using <b>wimappend</b>, multiple images may be added to a pipable WIM. This is supported, though it is less efficient than doing so with non-pipable WIMs because a pipable WIM is fully rebuilt each time it is appended to; and when piping such a WIM to <b>wimapply</b> to extract an image, some unneeded data will be sent over the pipe.</dd> 
<dt>•</dt> 
<dd>Although a pipable WIM image may be updated using <b>wimupdate</b>, it requires a full rebuild of the WIM file, making it less efficient than updating a non-pipable WIM.</dd> 
<dt>•</dt> 
<dd>Solid pipable WIMs are not yet supported.</dd>
</dl> <dl> 
<dt><b>--not-pipable</b></dt> 
<dd>With <b>wimappend</b>, rebuild the WIM file in the non-pipable (regular) format. This option is only useful if you happen to be adding an image to a pipable WIM (see <b>--pipable</b>) which you want in non-pipable format instead. Note that <b>wimoptimize</b>(1) can also be used to convert between non-pipable and pipable WIMs.</dd> 
<dt><b>--update-of</b>=[<i>WIMFILE</i>:]<i>IMAGE</i></dt> 
<dd>Hint that the image being captured or appended from <i>SOURCE</i> is mostly the same as the existing image <i>IMAGE</i> in <i>WIMFILE</i>, but captured at a later point in time, possibly with some modifications in the intervening time. This is designed to be used in incremental backups of the same filesystem or directory tree. <i>IMAGE</i> can be a 1-based index or name of an existing image in <i>WIMFILE</i>. It can also be a negative integer to index backwards into the images (e.g. -1 means the last existing image in <i>WIMFILE</i>).</dd>
<dd>When this option is provided, the capture or append of the new image will be optimized by not reading files that, based on metadata such as timestamps, appear not to have been modified since they were archived in the existing <i>IMAGE</i>. Barring manipulation of timestamps, this option only affects performance and does not change the resulting WIM image (but see note below).</dd> 
 
<dd>As shown, the full syntax for the argument to this option is to specify the WIM file, a colon, and the image; for example, &quot;--update-of mywim.wim:1&quot;. However, the WIM file and colon may be omitted if <b>--delta-from</b> is specified exactly once, in which case the WIM defaults to that specified in <b>--delta-from</b>, or if the operation is <b>wimappend</b> rather <b>wimcapture</b>, in which case the WIM defaults to the one being appended to.</dd> 
 
<dd>Note: in the Windows version of wimlib, it has been observed that <b>--update-of</b> mode is not completely reliable at detecting changes in file contents, sometimes causing the old contents of a few files to be archived rather than the current contents. The cause of this problem is that Windows does not immediately update a file's last modification timestamp after every write to that file. Unfortunately, there is no known way for applications like wimlib to automatically work around this bug. Manual workarounds are possible; theoretically, taking any action that causes the problematic files to be closed, such as restarting applications or the computer itself, should cause the files' last modification timestamps to be updated. Also note that wimlib compares file sizes as well as timestamps in determining whether a file has changed, which helps make the problem less likely to occur; and the problem does not occur on other operating systems such as Linux which maintain files' last modification timestamps correctly.</dd></dl>
<dl> 
<dt><b>--delta-from</b>=<i>WIMFILE</i></dt> 
<dd>Capture or append the new image as a &quot;delta&quot; from <i>WIMFILE</i>. Any file data that would ordinarily need to be archived in the new or updated WIM is omitted if it is already present in the <i>WIMFILE</i> on which the delta is being based. The resulting WIM will still contain a full copy of the image metadata, but this is typically only a small fraction of a WIM's total size.</dd>
<dd>This option can be specified multiple times, in which case the resulting delta WIM will only contain file data not present in any of the specified base WIMs.</dd> 
 
<dd>To operate on the resulting delta WIM using other commands such as <b>wimapply</b>, you must specify the delta WIM as the WIM file to operate on, but also reference the base WIM(s) using the <b>--ref</b> option. Beware: to retain the proper functioning of the delta WIM, you can only add, not delete, files and images to the base WIM(s) following the capture of a delta from it.</dd> 
 
<dd><b>--delta-from</b> may be combined with <b>--update-of</b> to increase the speed of capturing a delta WIM.</dd> 
 
<dd>As an example, consider the following backup and restore sequence:</dd></dl> <pre>(initial backup)
$ wimcapture /some/directory bkup-base.wim
(some days later, create second backup as delta from first)
$ wimcapture /some/directory bkup-2013-08-20.dwm \
	--update-of bkup-base.wim:-1 --delta-from bkup-base.wim
(restoring the second backup)
$ wimapply bkup-2013-08-20.dwm --ref=bkup-base.wim 1 \
	/some/directory</pre> 
<dl> 
 
<dd>However, note that as an alternative to the above sequence that used a delta WIM, the second backup could have simply been appended to the WIM as new image using <b>wimappend</b>. Delta WIMs should be used only if it's desired to base the backups or images on a separate, large file that is rarely modified.</dd> 
 
<dd><b>--delta-from</b> is supported by both <b>wimcapture</b> and <b>wimappend</b>.</dd> 
 
<dd>Delta WIMs are compatible with Microsoft's WIM software. For example, you can use the /ref option of ImageX to reference the base WIM(s), similar to above.</dd> 
 
<dd>Additional note: wimlib is generalized enough that you can in fact combine <b>--pipable</b> and <b>--delta-from</b> to create pipable delta WIMs. In such cases, the base WIM(s) must be captured as pipable as well as the delta WIM, and when applying an image, the base WIM(s) must be sent over the pipe after the delta WIM.</dd>
</dl>
<dl> 
<dt><b>--wimboot</b></dt> 
<dd>Mark the image as WIMBoot-compatible. See Microsoft's documentation for more information about WIMBoot. With <b>wimcapture</b> this option will set the compression type to XPRESS and the chunk size to 4096 bytes; these can, however, still be overridden through the <b>--compress</b> and <b>--chunk-size</b> parameters, respectively. In addition, this option will set the configuration file to <i>SOURCE</i>\Windows\System32\WimBootCompress.ini if present and accessible; however, this may still be overridden through the <b>--config</b> parameter.</dd> 
<dt><b>--unsafe-compact</b></dt> 
<dd>With <b>wimappend</b>, compact the WIM archive in-place and append any new data, eliminating &quot;holes&quot;. This is efficient, but in general this option should <i>not</i> be used because a failed or interrupted compaction will corrupt the WIM archive. For more information, see the documentation for this option to <b>wimoptimize</b>(1).</dd> 
<dt><b>--snapshot</b></dt> 
<dd>Create a temporary filesystem snapshot of the source directory and capture the files from it. Currently, this option is only supported on Windows, where it uses the Volume Shadow Copy Service (VSS). Using this option, you can create a consistent backup of the system volume of a running Windows system without running into problems with locked files. For the VSS snapshot to be successfully created, <b>wimlib-imagex</b> must be run as an Administrator, and it cannot be run in WoW64 mode (i.e. if Windows is 64-bit, then <b>wimlib-imagex</b> must be 64-bit as well).</dd> 
<dt><b>--create</b></dt> 
<dd>With <b>wimappend</b>, if the WIM file doesn't exist yet, then create it (like <b>wimcapture</b>).</dd>
</dl> <h2>NOTES</h2>
<p><b>wimappend</b> does not support appending an image to a split WIM.</p>
<p>Except when using <b>--unsafe-compact</b>, it is safe to abort a <b>wimappend</b> command partway through; however, after doing this, it is recommended to run <b>wimoptimize</b> to remove any data that was appended to the physical WIM file but not yet incorporated into the structure of the WIM, unless the WIM was being fully rebuilt (e.g. with <b>--rebuild</b>), in which case you should delete the temporary file left over.</p>
<p><b>wimlib-imagex</b> creates WIMs compatible with Microsoft's software (WIMGAPI, ImageX, DISM), with some caveats:</p>
<dl> 
<dt>•</dt> 
<dd>With <b>wimlib-imagex</b> on UNIX-like systems, it is possible to create a WIM image containing files with names differing only in case, or files with names containing the characters ':', '*', '?', '&quot;', '&lt;', '&gt;', '|', or '\', which are valid on POSIX-compliant filesystems but not Windows. Be warned that such files will not be extracted by default by the Windows version of <b>wimlib-imagex</b>, and (even worse) Microsoft's ImageX can be confused by such names and quit extracting the image partway through.</dd> 
<dt>•</dt> 
<dd>Pipable WIMs are incompatible with Microsoft's software. Pipable WIMs are created only if <i>WIMFILE</i> was specified as &quot;-&quot; (standard output) or if the <b>--pipable</b> flag was specified.</dd> 
<dt>•</dt> 
<dd>WIMs captured with a non-default chunk size (with the <b>--chunk-size</b> option) or as solid archives (with the <b>--solid</b> option) or with LZMS compression (with <b>--compress</b>=LZMS or <b>--compress</b>=recovery) have varying levels of compatibility with Microsoft's software. Generally, more recent versions of Microsoft's software are more compatible.</dd>
</dl> <h2>EXAMPLES</h2>
<p>First example: Create a new WIM 'mywim.wim' with LZX (&quot;maximum&quot;) compression that will contain a captured image of the directory tree 'somedir'. Note that the image name need not be specified and will default to 'somedir':</p> <p>wimcapture somedir mywim.wim</p> <p>Next, append the image of a different directory tree to the WIM created above:</p> <p>wimappend anotherdir mywim.wim</p> <p>Easy enough, and the above examples of imaging directory trees work on both UNIX-like systems and Windows. Next, capture a WIM with several non-default options, including XPRESS (&quot;fast&quot;) compression, extra integrity information, no messing with absolute symbolic links, and an image name and description:</p> <p>wimcapture somedir mywim.wim --compress=fast \</p>
<p>--check --norpfix &quot;Some Name&quot; &quot;Some Description&quot;</p> <p>On a UNIX-like system, capture a full NTFS volume into a new WIM using the <b>NTFS VOLUME CAPTURE (UNIX)</b> mode, and name the image &quot;Windows 7&quot;:</p> <p>wimcapture /dev/sda2 windows7.wim &quot;Windows 7&quot;</p> <p>or, on Windows, to capture a full NTFS volume you instead need to specify the root directory of the mounted volume, for example:</p> <p>wimcapture E:\ windows7.wim &quot;Windows 7&quot;</p> <p>Same as UNIX example above, but capture the WIM in the wimlib-specific &quot;pipable&quot; format that can be piped to <b>wimapply</b>:</p> <p>wimcapture /dev/sda2 windows7.wim &quot;Windows 7&quot; --pipable</p> <p>Same as above, but instead of writing the pipable WIM to the file &quot;windows7.wim&quot;, write it directly to standard output through a pipe into some other program &quot;someprog&quot;, which could, for example, be a program or script that streams the data to a server:</p> <p>wimcapture /dev/sda2 - &quot;Windows 7&quot; | someprog</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1), <b>wimapply</b>(1) <b>wimoptimize</b>(1)</p>
