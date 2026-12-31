---

title: "wimlib-imagex(1)"
name: "wimlib-imagex"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex/"
description: "wimlib-imagex – Extract, create, modify, or mount a WIM archive"
---

<p>wimlib-imagex – Extract, create, modify, or mount a WIM archive</p> <h2>SYNOPSIS</h2>
<pre><code>wimlib-imagex append arguments... (or wimappend arguments...)
wimlib-imagex apply arguments... (or wimapply arguments...)
wimlib-imagex capture arguments... (or wimcapture arguments...)
wimlib-imagex delete arguments... (or wimdelete arguments...)
wimlib-imagex dir arguments... (or wimdir arguments...)
wimlib-imagex export arguments... (or wimexport arguments...)
wimlib-imagex extract arguments... (or wimextract arguments...)
wimlib-imagex info arguments... (or wiminfo arguments...)
wimlib-imagex join arguments... (or wimjoin arguments...)
wimlib-imagex mount arguments... (or wimmount arguments...)
wimlib-imagex mountrw arguments... (or wimmountrw arguments...)
wimlib-imagex optimize arguments... (or wimoptimize arguments...)
wimlib-imagex split arguments... (or wimsplit arguments...)
wimlib-imagex unmount arguments... (or wimunmount arguments...)
wimlib-imagex update arguments... (or wimupdate arguments...)
wimlib-imagex verify arguments... (or wimverify arguments...)</code></pre><h2>DESCRIPTION</h2>
<p><b>wimlib-imagex</b> deals with archive files in the Windows Imaging (WIM) format. Its interface is similar to Microsoft's ImageX, but <b>wimlib-imagex</b> is cross-platform and has useful improvements and extensions.</p>
<p>To do its work, <b>wimlib-imagex</b> uses <b>wimlib</b>, an open source C library that provides interfaces for manipulating WIM archives. wimlib is completely independent from the equivalent Microsoft implementation (WIMGAPI, or wimgapi.dll). You can use wimlib in your own programs, although for command-line use <b>wimlib-imagex</b> already provides access to most of wimlib's functionality.</p> <h2>BACKGROUND INFORMATION</h2>
<p>The Windows Imaging (WIM) format was designed by Microsoft primarily for archiving Windows filesystems, such as NTFS. However, it can be used on other platforms as well, with some limitations. A WIM archive contains one or more images, each of which is a logically independent directory tree. Images are indexed starting from 1, and each may also have a name. File data is stored as content-addressable &quot;blobs&quot; that are deduplicated across the entire archive. Data may be compressed using one of several compression algorithms.</p>
<p>An update of the WIM format which Microsoft released with Windows 8 uses solid-mode LZMS compression to achieve a better compression ratio. Such files are also called &quot;ESD files&quot; and may have the .esd extension instead of .wim. wimlib fully supports these files except when they are encrypted.</p> <h2>COMMANDS</h2>
<p><b>wimlib-imagex</b> accepts one of a number of commands (listed above in <b>SYNOPSYS</b>), and additional arguments depending on the specific command. Although <b>wimlib-imagex</b> will print usage information with <b>--help</b> or if you invoke it incorrectly, the full documentation for each <b>wimlib-imagex</b> command can be found in the appropriate manual page.</p>
<p>Note: if appropriate hard links or batch files have been installed, a command <b>wimlib-imagex </b><i>COMMAND</i> can also be accessed as simply <b>wim</b><i>COMMAND</i>; for example, <b>wimapply</b> for <b>wimlib-imagex apply</b>. For brevity the documentation uses the shorter names.</p> <h2>GENERAL FEATURES</h2>
<p>The following are some of the general features, or use cases, currently supported by <b>wimlib-imagex</b>, and pointers to the relevant commands:</p>
<dl> 
<dt>•</dt> 
<dd>Display information about a WIM file (<b>wiminfo</b>)</dd> 
<dt>•</dt> 
<dd>List the files in a WIM image (<b>wimdir</b>)</dd> 
<dt>•</dt> 
<dd>Extract, or &quot;apply&quot;, a full WIM image (<b>wimapply</b>)</dd> 
<dt>•</dt> 
<dd>Extract files or directories from a WIM image (<b>wimextract</b>)</dd> 
<dt>•</dt> 
<dd>Capture a WIM image and save it to a new WIM file (<b>wimcapture</b>)</dd> 
<dt>•</dt> 
<dd>Capture a WIM image and append it to an existing WIM file (<b>wimappend</b>)</dd> 
<dt>•</dt> 
<dd>Modify a WIM image by adding, deleting, or renaming files (<b>wimupdate</b>)</dd> 
<dt>•</dt> 
<dd>(Linux only) Mount a WIM image read-only (<b>wimmount</b>)</dd> 
<dt>•</dt> 
<dd>(Linux only) Mount a WIM image read-write (<b>wimmountrw</b>)</dd> 
<dt>•</dt> 
<dd>Delete an image from a WIM file (<b>wimdelete</b>)</dd> 
<dt>•</dt> 
<dd>Export image(s) from a WIM file (<b>wimexport</b>)</dd> 
<dt>•</dt> 
<dd>Change the name or description of a WIM image (<b>wiminfo</b>)</dd> 
<dt>•</dt> 
<dd>Change the bootable image index of a WIM file (<b>wiminfo</b>)</dd> 
<dt>•</dt> 
<dd>Rebuild, and optionally recompress, a WIM file (<b>wimoptimize</b>)</dd> 
<dt>•</dt> 
<dd>Split a WIM file into multiple parts (<b>wimsplit</b>)</dd> 
<dt>•</dt> 
<dd>Join a split WIM (<b>wimjoin</b>)</dd> 
<dt>•</dt> 
<dd>Verify the validity and integrity of a WIM file (<b>wimverify</b>)</dd>
</dl> <h2>DETAILED FEATURES</h2>
<p>This section presents some of the interesting features of <b>wimlib-imagex</b> in more detail.</p>
<dl> 
<dt>•</dt> 
<dd>Multi-platform support. <b>wimlib-imagex</b> is supported on both UNIX-like systems (mainly Linux, but also FreeBSD, Mac OS X, etc.) and Windows. Most code is shared among all platforms, but platform-specific features are still supported when possible.</dd> 
<dt>•</dt> 
<dd>XPRESS, LZX, and LZMS compression and decompression. wimlib contains advanced implementations of all these compression algorithms. These have been improved over time and now usually outperform and outcompress their Microsoft equivalents, while remaining fully compatible.</dd> 
<dt>•</dt> 
<dd>Solid-mode compression, or &quot;ESD file&quot;, support. &quot;ESD files&quot; are an updated WIM format that uses solid LZMS compression to achieve a better compression ratio.</dd> 
<dt>•</dt> 
<dd>Multithreaded compression. By default, wimlib's data compression is multithreaded and will use all available processors.</dd> 
<dt>•</dt> 
<dd>On UNIX-like systems, integration with libntfs-3g allows capturing a WIM image directly from an NTFS volume, or applying a WIM image directly to an NTFS volume. This allows saving and restoring NTFS-specific data and metadata, such as security descriptors and named data streams, which would otherwise only be supported on Windows.</dd> 
<dt>•</dt> 
<dd>On UNIX-like systems, optional support for saving and restoring standard UNIX file permissions (owner/group/mode), UNIX special files, and extended attributes. (This is a wimlib extension; Microsoft's WIM software ignores this extra information.)</dd> 
<dt>•</dt> 
<dd>On Linux, support for mounting WIM images with FUSE (Filesystem in UserSpacE), both readonly and read-write.</dd> 
<dt>•</dt> 
<dd>Split WIMs. A split WIM is a WIM archive split into multiple parts. <b>wimsplit</b> can create a split WIM from a standalone WIM, and <b>wimjoin</b> can create a standalone WIM from a split WIM.</dd> 
<dt>•</dt> 
<dd>Delta WIMs. A delta WIM contains image metadata but excludes file data already present in another WIM file. A delta WIM can be created using <b>wimcapture</b> with the <b>--delta-from</b> option.</dd> 
<dt>•</dt> 
<dd>&quot;Pipable&quot; WIMs. As a wimlib extension (not compatible with the Microsoft implementation), <b>wimcapture</b> supports capturing a WIM file to standard output in a special &quot;pipable&quot; format which can later be applied by sending it to <b>wimapply</b> on standard input. Among other things, this can be used to pipe images to or from a server over the network to implement fast filesystem imaging and restore.</dd> 
<dt>•</dt> 
<dd>Support for WIM integrity tables. Although file data in WIM archives is always checksummed, there can also be an extra set of checksums (an &quot;integrity table&quot;) associated with the WIM file itself to provide extra integrity assurance. The <b>--check</b> option to several <b>wimlib-imagex</b> commands can be used to verify or add these extra checksums.</dd> 
<dt>•</dt> 
<dd>Fast incremental backups. Because WIM archives use content-addressible file data, the contents of files are automatically deduplicated. In addition, using the <b>--update-of</b> option of <b>wimcapture</b> or <b>wimappend</b>, you can optimize an image capture so that files that are unmodified based on timestamps are not even read from disk.</dd> 
<dt>•</dt> 
<dd>Windows-specific image metadata support. When capturing an image of a Windows operating system, wimlib will automatically populate XML metadata fields such as the Windows OS version details by scanning well-known system files.</dd> 
<dt>•</dt> 
<dd>WIMBoot support. On Windows 8.1 and later, files can be &quot;externally backed&quot; by a WIM archive with the help of Microsoft's Windows Overlay Filesystem (WOF) filter driver. With the <b>--wimboot</b> option, <b>wimapply</b> will extract &quot;pointer files&quot; to the WIM archive rather than the files themselves.</dd> 
<dt>•</dt> 
<dd>VSS snapshot support. On Windows, <b>wimcapture</b> or <b>wimappend</b> with the <b>--snapshot</b> option will automatically create a temporary VSS snapshot and capture the image from it. This can be used to image a &quot;live&quot; Windows system.</dd> 
<dt>•</dt> 
<dd>Long path support on Windows. <b>wimlib-imagex</b> can capture and apply files with paths exceeding the MAX_PATH (260 character) limitation of the Win32 subsystem.</dd> 
<dt>•</dt> 
<dd>Non-Administrator support on Windows. You can run <b>wimlib-imagex</b> without Administrator rights, subject to some limitations.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>The following options work for all <b>wimlib-imagex</b> commands:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display the help, then exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the version and legal information, then exit.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress informational and progress messages.</dd>
</dl> <h2>CASE SENSITIVITY</h2>
<p>By default, the case sensitivity of <b>wimlib-imagex</b> differs somewhat between UNIX-like systems and Windows. WIM images may (but usually do not) have multiple files with the same case-insensitive name. Internally, wimlib stores filenames as case-sensitive, but on Windows paths actually provided by the user for use in a WIM image (e.g. for extracting, adding, renaming, or deleting files) will by default be treated as case-insensitive in order to get the &quot;expected&quot; behavior. This differs from the default behavior on UNIX-like systems, where such paths will be treated as case-sensitive.</p>
<p>Note that with case insensitivity, a path component may in general be ambiguous due to multiple files or directories having the same case-insensitive name. In such cases, if there is a file or directory with an exactly matching name, it is chosen; otherwise, one of the case-insensitively matching file or directories is chosen arbitrarily.</p>
<p>The default case sensitivity of <b>wimlib-imagex</b> can be overridden by explicitly setting the environmental variable <b>WIMLIB_IMAGEX_IGNORE_CASE</b> to 1, in which case such paths will be treated case insensitively, or 0, in which such paths will be treated case sensitively.</p>
<p>Regardless of these settings, options and non-path arguments must be specified in lower case.</p> <h2>LICENSE</h2>
<p>wimlib-imagex may be redistributed and/or modified under the terms of the GNU General Public License; either version 3 of the License, or (at your option) any later version. There is NO WARRANTY, to the extent permitted by law.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <i>https://wimlib.net/forums/</i>. Feedback and suggestions are also welcome.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimappend/">wimappend</a></b>(1), <b>wimapply</b>(1), <b>wimcapture</b>(1), <b>wimdelete</b>(1), <b>wimdir</b>(1), <b>wimexport</b>(1), <b>wimextract</b>(1), <b>wiminfo</b>(1), <b>wimjoin</b>(1), <b>wimmount</b>(1), <b><a href="/docs/linux/man/1-wimmountrw/">wimmountrw</a></b>(1), <b>wimoptimize</b>(1), <b>wimsplit</b>(1), <b><a href="/docs/linux/man/1-wimunmount/">wimunmount</a></b>(1), <b>wimupdate</b>(1), <b>wimverify</b>(1),</p>
