---
title: "scrub-files(1)"
name: "scrub-files"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrub-files/"
description: "scrub-files – securely erase files by filling with random data first."
---

<p>scrub-files – securely erase files by filling with random data first.</p> <h2>SYNOPSIS</h2>
<pre><code>scrub [options] paths...</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to securely erase files. This is accomplished by filling the file with random data in pre-sized chunks. Multiple passes of random data may also be used. The pre-sized chunks are used to remove information about exact original file size. Other options include random renaming of the original file before deletion and the use of truncation to break down meta-data on what blocks in the file system were originally associated with a securely deleted file. This is specifically intended to make it harder to perform forensic analysis on securely erased files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--blocksize</b><i> size</i></dt> 
<dd>Set the default block size (in 1 k increments) for scrub-files to use when writing random data. This effects both the final file length, which will be aligned to the specified size, and the way the truncate option decomposes files. The default is 1k.</dd> 
<dt><b>--follow</b></dt> 
<dd>Dereference and follow symlinks, erasing the target file.</dd> 
<dt><b>--passes=</b><i>count</i></dt> 
<dd>The number of passes used when writing random data. The default is 1 pass.</dd> 
<dt><b>--recursive</b></dt> 
<dd>If argument is a directory, recursively scan directory and any subdirectory contents as arguments.</dd> 
<dt><b>--rename</b></dt> 
<dd>Rename the file randomly before deletion to clear persistent inode data.</dd> 
<dt><b>--truncate</b></dt> 
<dd>Decompose the file through truncation to break down file system page maps.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display each file being processed to the console.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>scrub-files</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
