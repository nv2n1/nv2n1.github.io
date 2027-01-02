---
title: "mdsum(1)"
name: "mdsum"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdsum/"
description: "mdsum – compute file digests using any supported algorithms."
---

<p>mdsum – compute file digests using any supported algorithms.</p> <h2>SYNOPSIS</h2>
<pre><code>mdsum [options] [paths...]</code></pre><h2>DESCRIPTION</h2>
<p>This command computes a message digest for one or more specified files. If no files are specified, then stdin can be used. Any digest algorithm available in libusecure may be selected and used. Entire directory trees may also be examined and computed using the -R (--recursive) option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--digest=</b><i>name</i></dt> 
<dd>Specify name of digest algorithm. By default md5 will be used, unless the command is executed through a symlink which happens to match an algorithm name.</dd> 
<dt><b>--follow</b></dt> 
<dd>Dereference and follow symlinks. Otherwise they are ignored.</dd> 
<dt><b>--recursive</b></dt> 
<dd>If argument is a directory, recursively scan directory and any subdirectory contents as arguments.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>mdsum</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
