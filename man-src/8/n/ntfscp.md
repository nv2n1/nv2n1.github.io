---
title: "ntfscp(8)"
name: "ntfscp"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfscp/"
description: "ntfscp – copy file to an NTFS volume."
---

<p>ntfscp – copy file to an NTFS volume.</p> <h2>SYNOPSIS</h2>
<pre><code>ntfscp [options] device source_file
    destination</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfscp</b> will copy file to an NTFS volume. <i>destination</i> can be either file or directory. In case if <i>destination</i> is directory specified by name then <i>source_file</i> is copied into this directory, in case if <i>destination</i> is directory and specified by inode number then unnamed data attribute is created for this inode and <i>source_file</i> is copied into it (WARNING: it's unusual to have unnamed data streams in the directories, think twice before specifying directory by inode number).</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfscp</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-a</b>, <b>--attribute</b> NUM</dt> 
<dd>Write to this attribute.</dd> 
<dt><b>-i</b>, <b>--inode</b></dt> 
<dd>Treat <i>destination</i> as inode number.</dd> 
<dt><b>-m</b>, <b>--min-fragments</b></dt> 
<dd>Minimize fragmentation when allocating space to the attribute. This is mostly useful when creating big files.</dd> 
<dt><b>-N</b>, <b>--attr-name</b> NAME</dt> 
<dd>Write to attribute with this name.</dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Use this option to make a test run before doing the real copy operation. Volume will be opened read-only and no write will be done.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not working with a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-t</b>, <b>--timestamp</b></dt> 
<dd>Copy the modification time of source_file to destination. This is not compatible with <b>--attr-name</b> and <b>--attribute</b>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license <b>ntfscp</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages.</dd>
</dl> <h2>DATA STREAMS</h2>
<p>All data on NTFS is stored in streams, which can have names. A file can have more than one data streams, but exactly one must have no name. The size of a file is the size of its unnamed data stream. Usually when you don't specify stream name you are access to unnamed data stream. If you want access to named data stream you need to add &quot;:stream_name&quot; to the filename. For example: by opening &quot;some.mp3:artist&quot; you will open stream &quot;artist&quot; in &quot;some.mp3&quot;. But windows usually prevent you from accessing to named data streams, so you need to use some program like FAR or utils from cygwin to access named data streams.</p> <h2>EXAMPLES</h2>
<p>Copy new_boot.ini from /home/user as boot.ini to the root of an /dev/hda1 NTFS volume:</p> <p><b>ntfscp /dev/hda1 /home/user/new_boot.ini boot.ini</b></p>
<p>Copy myfile to C:\some\path\myfile:stream (assume that /dev/hda1 letter in windows is C):</p><p><b>ntfscp -N stream /dev/hda1 myfile /some/path</b></p>
 <h2>BUGS</h2>
<p>There are no known problems with <b>ntfscp</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfscp</b> was written by Yura Pakhuchiy, with contributions from Anton Altaparmakov and Hil Liao. It was ported to ntfs-3g by Erik Larsson.</p> <h2>DEDICATION</h2>
<p>With love to Marina Sapego.</p> <h2>AVAILABILITY</h2>
<p><b>ntfscp</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
