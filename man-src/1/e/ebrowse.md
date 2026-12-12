---

title: "ebrowse(1)"
name: "ebrowse"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebrowse/"
description: "ebrowse – create a class hierarchy database"
---

<p> ebrowse &#8211; create a class hierarchy database </p>
<h2>SYNOPSIS</h2>
<p> <code>ebrowse</code> [<i>options</i>] [<i>FILES</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> This manual page documents briefly the <code>ebrowse</code> command. Full documentation is available in the GNU Info format. </p>
<p> <code>ebrowse</code> is used to create the database used by the class browser in Emacs. </p>
<h2>OPTIONS</h2>
<p> The program follows the usual GNU command line syntax, with long options starting with two dashes (&quot;-&quot;).</p>
<dl>
<dt><code>-a, --append</code></dt>
<dd> append output to existing file</dd>
<dt><code>-f, --files=FILES</code></dt>
<dd> read input file names from <i>FILE</i></dd>
<dt><code>-I, --search-path=LIST</code></dt>
<dd> set search path for input files</dd>
<dt><code>-m, --min-regexp-length=N</code></dt>
<dd> set minimum regexp length to <i>N</i></dd>
<dt><code>-M, --max-regexp-length=N</code></dt>
<dd> set maximum regexp length to <i>N</i></dd>
<dt><code>-n, --no-nested-classes</code></dt>
<dd> exclude nested classes</dd>
<dt><code>-o, --output-file=FILE</code></dt>
<dd> set output file name to <i>FILE</i></dd>
<dt><code>-p, --position-info</code></dt>
<dd> print info about position in file</dd>
<dt><code>-s, --no-structs-or-unions</code></dt>
<dd> don&#8217;t record structs or unions</dd>
<dt><code>-v, --verbose</code></dt>
<dd> be verbose</dd>
<dt><code>-V, --very-verbose</code></dt>
<dd> be very verbose</dd>
<dt><code>-x, --no-regexps</code></dt>
<dd> don&#8217;t record regular expressions</dd>
<dt><code>--help</code></dt>
<dd> display this help</dd>
<dt><code>--version</code></dt>
<dd> display version info</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-emacs/">emacs</a></code>(1), <code><a href="/docs/linux/man/1-etags/">etags</a></code>(1), and the full documentation for <code>ebrowse</code> which is maintained as a Texinfo manual. If the <code>info</code> and <code>ebrowse</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info ebrowse</code></dd></dl>
<p> should give you access to the complete manual.</p>
<h2>AUTHOR</h2>
<p> <i>Ebrowse</i> was written by Gerd Moellmann.</p>
<h2>COPYING</h2>
<p> Copyright 2008-2019 Free Software Foundation, Inc. </p>
<p> Permission is granted to make and distribute verbatim copies of this document provided the copyright notice and this permission notice are preserved on all copies. </p>
<p> Permission is granted to copy and distribute modified versions of this document under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one. </p>
<p> Permission is granted to copy and distribute translations of this document into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Free Software Foundation. </p>
