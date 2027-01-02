---
title: "args(1)"
name: "args"
section: "1"
letter: "a"
url: "/docs/linux/man/1-args/"
description: "args – manipulate and output command arguments."
---

<p>args – manipulate and output command arguments.</p> <h2>SYNOPSIS</h2>
<pre><code>args [options] args...</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to manipulate and echo command line arguments to standard out. This can include adding quotes around each argument passed or a separator, or to output each argument on a separate line. The program source also offers a basic example of how to use shell argument parsing and localization in ucommon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--delim=</b><i>char</i></dt> 
<dd>Set a deliminator character, such as ',', to use between each argument when outputting arguments.</dd> 
<dt><b>--directory</b></dt> 
<dd>If argument is a directory, list directory contents as arguments.</dd> 
<dt><b>--follow</b></dt> 
<dd>If argument is a directory and a symlink, follow symlinks recursively.</dd> 
<dt><b>--lines</b></dt> 
<dd>Output each argument on a separate line.</dd> 
<dt><b>--quote=</b><i>char|pair</i></dt> 
<dd>Set a quote or special leading and trailing pair of characters to surround each argument with when output. A typical use might be --quote=() to surround arguments in parenthesis.</dd> 
<dt><b>--recursive</b></dt> 
<dd>If argument is a directory, recursively scan directory and any subdirectory contents as arguments.</dd> 
<dt><b>--reverse</b></dt> 
<dd>Reverse order of arguments.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>args</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
