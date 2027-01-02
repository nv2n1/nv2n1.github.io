---
title: "sqfs2tar(1)"
name: "sqfs2tar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqfs2tar/"
description: "sqfs2tar – turn a SquashFS image into a tar archive"
---

<p>sqfs2tar – turn a SquashFS image into a tar archive</p> <h2>SYNOPSIS</h2>
<pre><code>sqfs2tar [OPTIONS...] &lt;sqfsfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Quickly and painlessly turn a SquashFS filesystem image into a tar archive that can then be examined and processed by any tool that can work on tar archives. The resulting archive is written to stdout.</p>
<p>Possible options:</p>
<dl> 
<dt><b>--compressor</b>, <b>-c</b> &lt;name&gt;</dt> 
<dd>By default the result is a raw, uncompressed tar ball. Using this option it is possible to select a stream compression format (such as <b>gzip</b>, <b>xz</b>, <b>zstd</b> or <b>bzip2</b>) to use for the output archive. <p>Run <b>sqfs2tar --help</b> to get a list of all available compressors.</p> </dd> 
<dt><b>--root-becomes</b>, <b>-r</b> &lt;dir&gt;</dt> 
<dd>Prefix all paths in the tarball with the given directory name and add an entry for this directory that receives all meta data (permissions, ownership, extended attributes, et cetera) of the root inode. <p>The special value <b>.</b> can be used since many tar archivers themselves pack the attributes of the root directory that way and naturally support this.</p> <p>If this option is not used, all meta data from the root inode IS LOST!</p> </dd> 
<dt><b>--subdir</b>, <b>-d</b> &lt;dir&gt;</dt> 
<dd>Unpack the given sub directory instead of the filesystem root. Can be specified more than once to select multiple directories. If only one is specified, it becomes the new root of the archive filesystem tree.</dd> 
<dt><b>--keep-as-dir</b>, <b>-k</b></dt> 
<dd>If <b>--subdir</b> is used only once, don't make the subdir the archive root, instead keep it as prefix for all unpacked files. Using <b>--subdir</b> more than once implies <b>--keep-as-dir</b>.</dd> 
<dt><b>--no-xattr</b>, <b>-X</b></dt> 
<dd>Discard extended attributes from the SquashFS image. The default behavior is to copy all xattrs attached to SquashFS inodes into the resulting tar archive.</dd> 
<dt><b>--no-hard-links</b>, <b>-L</b></dt> 
<dd>Normally, sqfs2tar runs hard link detection and generates hard links for entries that refer to the same inode. If this flag is set, hard link detection is not performed and duplicate data records are generated instead.</dd> 
<dt><b>--no-skip</b>, <b>-s</b></dt> 
<dd>Abort if a file cannot be stored in a tar archive. For instance, the tar format does not support socket files, but SquashFS does. The default behaviour of <b>sqfs2tar</b> is to emit a warning to stderr and skip the entry. If this flag is set, processing is aborted and <b>sqfs2tar</b> exits with an error status.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print help text and exit.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>The output format is pre-POSIX ustar using GNU extensions where necessary. Experimentation determined that this is most widely supported by activeley used tar implementations (besides GNU tar), even more than the newer POSIX format with PAX extensions.</p>
<p>If any file or directory is encountered that cannot be converted, it is skipped and a warning is written to stderr. Unless the <b>--no-skip</b> option is set, which aborts processing if a file cannot be converted.</p>
<p>This mainly affects socket files which are supported by SquashFS but not by POSIX tar, GNU tar or PAX.</p>
<p>Since the tar format contains a sequence of files with absolute names, it has no direct concept of a tree or an unnamed root node. Consequently, meta data from the SquashFS root inode is lost, unless the <b>--root-becomes</b> option is used.</p>
<p>The output archive can optionally be compressed. Default settings are used for the supported compressors and there is currently no intention to expose finer grained control over them. To set custom compressor flags, create an uncompressed archive and pipe it into a dedicated compressor process.</p>
 <h2>EXAMPLES</h2>
<p>Turn a SquashFS image into a tar archive:</p>
<dl> 
 
<dd>sqfs2tar rootfs.sqfs &gt; rootfs.tar</dd>
</dl>
<dl> 
<dt>Creating a compressed archive with gzip headers:</dt> 

<dd>sqfs2tar --compressor gzip rootfs.sqfs &gt; rootfs.tar.gz</dd></dl>
<dl> 
<dt>Compressing the output archive, but using custom compressor flags:</dt> 

<dd>sqfs2tar rootfs.sqfs | xz -9e &gt; rootfs.tar.xz</dd></dl> <h2>SEE ALSO</h2>
<p>rdsquashfs(1), tar2sqfs(1)</p> <h2>AUTHOR</h2>
<p>Written by David Oberhollenzer.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 David Oberhollenzer License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
