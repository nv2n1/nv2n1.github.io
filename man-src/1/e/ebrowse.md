---

title: "ebrowse(1)"
name: "ebrowse"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebrowse/"
description: "ebrowse – create a class hierarchy database"
---

<p>ebrowse – create a class hierarchy database</p> <h2>SYNOPSIS</h2>
<pre><code>ebrowse [options] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ebrowse</b> command. Full documentation is available in the GNU Info format.</p>
<p><b>ebrowse</b> is used to create the database used by the class browser in Emacs.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (&quot;-&quot;).</p>
<dl> 
<dt><b>-a, --append</b></dt> 
<dd>append output to existing file</dd> 
<dt><b>-f, --files=FILES</b></dt> 
<dd>read input file names from <i>FILE</i></dd> 
<dt><b>-I, --search-path=LIST</b></dt> 
<dd>set search path for input files</dd> 
<dt><b>-m, --min-regexp-length=N</b></dt> 
<dd>set minimum regexp length to <i>N</i></dd> 
<dt><b>-M, --max-regexp-length=N</b></dt> 
<dd>set maximum regexp length to <i>N</i></dd> 
<dt><b>-n, --no-nested-classes</b></dt> 
<dd>exclude nested classes</dd> 
<dt><b>-o, --output-file=FILE</b></dt> 
<dd>set output file name to <i>FILE</i></dd> 
<dt><b>-p, --position-info</b></dt> 
<dd>print info about position in file</dd> 
<dt><b>-s, --no-structs-or-unions</b></dt> 
<dd>don't record structs or unions</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-V, --very-verbose</b></dt> 
<dd>be very verbose</dd> 
<dt><b>-x, --no-regexps</b></dt> 
<dd>don't record regular expressions</dd> 
<dt><b>--help</b></dt> 
<dd>display this help</dd> 
<dt><b>--version</b></dt> 
<dd>display version info</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), <b><a href="/docs/linux/man/1-etags/">etags</a></b>(1), and the full documentation for <b>ebrowse</b> which is maintained as a Texinfo manual. If the <b>info</b> and <b>ebrowse</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ebrowse</b></dd>
</dl>
<p>should give you access to the complete manual.</p> <h2>AUTHOR</h2>
<p><i>Ebrowse</i> was written by Gerd Moellmann.</p> <h2>COPYING</h2>
<p>Copyright 2008–2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this document provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this document under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this document into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Free Software Foundation.</p>
