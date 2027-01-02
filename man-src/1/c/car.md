---
title: "car(1)"
name: "car"
section: "1"
letter: "c"
url: "/docs/linux/man/1-car/"
description: "car – crytographic archiver."
---

<p>car – crytographic archiver.</p> <h2>SYNOPSIS</h2>
<pre><code>car [options] [paths...]
car --decode [.carfile]</code></pre><h2>DESCRIPTION</h2>
<p>Creates and decodes portable cross-platform crytographic archives. An archive can be a collection of files, or an in-stream message that is piped. Output can be to a binary .car file, or ascified text. A symmetric cipher is used, and the passhrase is hashed to form a key.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cipher=</b><i>name</i></dt> 
<dd>Specify symmetric cipher. By default 256 bit aes is used.</dd> 
<dt><b>--decrypt</b></dt> 
<dd>Specify decryption operation on an existing car stream or file. If no file is specified, stdin is used.</dd> 
<dt><b>--digest=</b><i>name</i></dt> 
<dd>Specify name of digest algorithm. By default sha will be used.</dd> 
<dt><b>--follow</b></dt> 
<dd>Dereference and follow symlinks. Otherwise they are ignored.</dd> 
<dt><b>--output=</b><i>filename</i></dt> 
<dd>Specify output file for a new archive. By default stdout is used.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Always overwrite existing files without prompting.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Non-interactive and no status output.</dd> 
<dt><b>--recursive</b></dt> 
<dd>If argument is a directory, recursively scan directory and any subdirectory contents as arguments.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>car</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
