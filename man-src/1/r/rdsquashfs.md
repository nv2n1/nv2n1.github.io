---
title: "rdsquashfs(1)"
name: "rdsquashfs"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdsquashfs/"
description: "rdsquashfs – tool to examine or uncompress SquashFS filesystems"
---

<p>rdsquashfs – tool to examine or uncompress SquashFS filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>rdsquashfs [OPTIONS] &lt;squashfs-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>View or extract the contents of a squashfs image.</p>
<p>The following options can be used to specify what operation to perform. One of those has to be present:</p>
<dl> 
<dt><b>--list</b>, <b>-l</b> &lt;path&gt;</dt> 
<dd>Produce a directory listing similar to <b>ls -l</b> for a given path in the SquashFS image.</dd> 
<dt><b>--cat</b>, <b>-c</b> &lt;path&gt;</dt> 
<dd>If the specified path is a regular file in the image, extract it and dump its contents to stdout.</dd> 
<dt><b>--xattr</b>, <b>-x</b> &lt;path&gt;</dt> 
<dd>If the inode that the specified path resolves to has extended attributes, dump them as key value pairs to stdout.</dd> 
<dt><b>--unpack-path</b>, <b>-u</b> &lt;path&gt;</dt> 
<dd>Unpack the specified sub directory from the image. To unpack everything, simply specify /.</dd> 
<dt><b>--describe</b>, <b>-d</b></dt> 
<dd>Produce a file listing from the image compatible with the format consumed by gensquashfs.</dd> 
<dt><b>--stat</b>, <b>-s</b> &lt;path&gt;</dt> 
<dd>Dump all available information about the inode that the path refers to, including SquashFS specific internals such as the on-disk layout of a file or the fast lookup index stored in an extended directory inode.</dd>
</dl>
<p>The following options can be used to control the behaviour of the specified operation:</p>
<dl> 
<dt><b>--unpack-root</b>, <b>-p</b> &lt;path&gt;</dt> 
<dd>If used with <b>--unpack-path</b>, this is where the data is unpacked to. If used with <b>--describe</b>, this is used as a prefix for the input path of regular files.</dd> 
<dt><b>--no-dev</b>, <b>-D</b></dt> 
<dd>Skip device special files when parsing the filesystem tree.</dd> 
<dt><b>--no-sock</b>, <b>-S</b></dt> 
<dd>Skip socket files when parsing the filesystem tree.</dd> 
<dt><b>--no-fifo</b>, <b>-F</b></dt> 
<dd>Skip named pipes when parsing the filesystem tree.</dd> 
<dt><b>--no-slink</b>, <b>-L</b></dt> 
<dd>Skip symbolic links when parsing the filesystem tree.</dd> 
<dt><b>--no-empty-dir</b>, <b>-E</b></dt> 
<dd>Skip empty directories, including ones that are empty after applying the above rules.</dd>
</dl>
<p>The following options are specific to unpacking files from a SquashFS image to disk:</p>
<dl> 
<dt><b>--no-sparse</b>, <b>-Z</b></dt> 
<dd>Do not create sparse files. Always unpack sparse files by writing blocks of zeros to disk.</dd> 
<dt><b>--set-xattr</b>, <b>-X</b></dt> 
<dd>Set the extended attributes from the SquashFS image.</dd> 
<dt><b>--set-times</b>, <b>-T</b></dt> 
<dd>Set the create and modify timestamps of the file to the mtime from the SquashFS image.</dd> 
<dt><b>--chmod</b>, <b>-C</b></dt> 
<dd>Change permission flags of unpacked files to those stored in the SquashFS image.</dd> 
<dt><b>--chown</b>, <b>-O</b></dt> 
<dd>Change ownership of unpacked files to the UID/GID set in the SquashFS image.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Do not print out progress while unpacking.</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print help text and exit.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gensquashfs(1), sqfs2tar(1), sqfsdiff(1)</p> <h2>AUTHOR</h2>
<p>Written by David Oberhollenzer.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 David Oberhollenzer License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
