---
title: "UnixLabels.LargeFile(3)"
name: "unixlabels-largefile"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unixlabels-largefile/"
description: "UnixLabels.LargeFile – File operations on large files."
---

<p>UnixLabels.LargeFile – File operations on large files.</p> <h2>Module</h2>
<p>Module UnixLabels.LargeFile</p> <h2>Documentation</h2>
<p>Module <b>LargeFile</b> <br/> : <b>sig end</b></p>

<p>File operations on large files. This sub-module provides 64-bit variants of the functions <b>UnixLabels.LargeFile.lseek</b> (for positioning a file descriptor), <b>UnixLabels.LargeFile.truncate</b> and <b>UnixLabels.LargeFile.ftruncate</b> (for changing the size of a file), and <b>UnixLabels.LargeFile.stat</b> , <b>UnixLabels.LargeFile.lstat</b> and <b>UnixLabels.LargeFile.fstat</b> (for obtaining information on files). These alternate functions represent positions and sizes by 64-bit integers (type <b>int64</b> ) instead of regular integers (type <b>int</b> ), thus allowing operating on files whose sizes are greater than <b>max_int</b> .</p>

<p><i>val lseek</i> : <b>UnixLabels.file_descr -&gt; int64 -&gt; mode:UnixLabels.seek_command -&gt; int64</b></p>
<p>See <b>lseek</b> .</p>

<p><i>val truncate</i> : <b>string -&gt; len:int64 -&gt; unit</b></p>
<p>See <b>truncate</b> .</p>

<p><i>val ftruncate</i> : <b>UnixLabels.file_descr -&gt; len:int64 -&gt; unit</b></p>
<p>See <b>ftruncate</b> .</p>

<p><i>type stats</i> = <b>Unix.LargeFile.stats</b> = { <br/> st_dev : <b>int</b> ; (* Device number <br/> *) <br/> st_ino : <b>int</b> ; (* Inode number <br/> *) <br/> st_kind : <b>UnixLabels.file_kind</b> ; (* Kind of the file <br/> *) <br/> st_perm : <b>UnixLabels.file_perm</b> ; (* Access rights <br/> *) <br/> st_nlink : <b>int</b> ; (* Number of links <br/> *) <br/> st_uid : <b>int</b> ; (* User id of the owner <br/> *) <br/> st_gid : <b>int</b> ; (* Group ID of the file's group <br/> *) <br/> st_rdev : <b>int</b> ; (* Device ID (if special file) <br/> *) <br/> st_size : <b>int64</b> ; (* Size in bytes <br/> *) <br/> st_atime : <b>float</b> ; (* Last access time <br/> *) <br/> st_mtime : <b>float</b> ; (* Last modification time <br/> *) <br/> st_ctime : <b>float</b> ; (* Last status change time <br/> *) <br/> }</p>

<p><i>val stat</i> : <b>string -&gt; stats</b></p>

<p><i>val lstat</i> : <b>string -&gt; stats</b></p>

<p><i>val fstat</i> : <b>UnixLabels.file_descr -&gt; stats</b></p>
