---
title: "fsextinfo(1)"
name: "fsextinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsextinfo/"
description: "fsextinfo – determines information about an Extended File System (ext) volume"
---

<p><code>fsextinfo</code> – determines information about an Extended File System (ext) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsextinfo</code></td> <td>[<code>-B</code> <var>bodyfile</var>] [<code>-E</code> <var>inode_number</var>] [<code>-F</code> <var>path</var>] [<code>-o</code> <var>offset</var>] [<code>-dhHvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsextinfo</code> is a utility to determine information about an Extended File System (ext) volume</p>
<p><code>fsextinfo</code> is part of the <code>libfsext</code> package. <code>libfsext</code> is a library to access the Extended File System (ext) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code> <var>bodyfile</var></dt> 
<dd>output file system information as a bodyfile</dd> 
<dt><code>-d</code></dt> 
<dd>calculate a MD5 hash of a file entry to include in the bodyfile</dd> 
<dt><code>-E</code> <var>inode_number</var></dt> 
<dd>show information about a specific inode or &quot;all&quot;</dd> 
<dt><code>-F</code> <var>path</var></dt> 
<dd>show information about a specific file entry path</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-H</code></dt> 
<dd>shows the file system hierarchy</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># fsextinfo ext4.raw
fsextinfo 20220727

Extended File System information:

Volume information:
        File system                     : ext4
        Label                           : ext4_test
        Compatible features             : 0x0000003c
                Has journal (EXT3_FEATURE_COMPAT_HAS_JOURNAL)
                Have extended inode attributes (EXT2_FEATURE_COMPAT_EXT_ATTR)
                Resizable volume (EXT2_FEATURE_COMPAT_RESIZE_INO)
                Use directory hash index (EXT2_FEATURE_COMPAT_DIR_INDEX)

        Incompatible features           : 0x000002c2
                Has directory type (EXT2_FEATURE_INCOMPAT_FILETYPE)
                Has extents (EXT4_FEATURE_INCOMPAT_EXTENTS)
                Has 64-bit support (EXT4_FEATURE_INCOMPAT_64BIT)
                (EXT4_FEATURE_INCOMPAT_FLEX_BG)

        Read-only compatible features   : 0x0000046b
                Has sparse superblocks and group descriptor tables (EXT2_FEATURE_RO_COMPAT_SPARSE_SUPER)
                Contains large files (EXT2_FEATURE_RO_COMPAT_LARGE_FILE)
                (EXT4_FEATURE_RO_COMPAT_HUGE_FILE)
                (EXT4_FEATURE_RO_COMPAT_DIR_NLINK)
                (EXT4_FEATURE_RO_COMPAT_EXTRA_ISIZE)
                (EXT4_FEATURE_RO_COMPAT_METADATA_CSUM)

        Number of inodes                : 1024
        Last mount path                 : /mnt/ext4
        Last mount time                 : Jul 22, 2021 14:07:32 UTC
        Last written time               : Jul 22, 2021 14:07:33 UTC

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libfsext/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2022, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
