---

title: "infobrowser(1)"
name: "infobrowser"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infobrowser/"
description: "info – read Info documents"
---

<p>info – read Info documents</p> <h2>SYNOPSIS</h2>
<pre><code>info [OPTION]... [MENU-ITEM...]</code></pre><h2>DESCRIPTION</h2>
<p>Read documentation in Info format.</p> <h3>Frequently-used options:</h3>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>use all matching manuals</dd> 
<dt><b>-k</b>, <b>--apropos</b>=<i>STRING</i></dt> 
<dd>look up STRING in all indices of all manuals</dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>DIR</i></dt> 
<dd>add DIR to INFOPATH</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>MANUAL</i></dt> 
<dd>specify Info manual to visit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--index-search</b>=<i>STRING</i></dt> 
<dd>go to node pointed by index entry STRING</dd> 
<dt><b>-n</b>, <b>--node</b>=<i>NODENAME</i></dt> 
<dd>specify nodes in first visited Info file</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>output selected nodes to FILE</dd> 
<dt><b>--subnodes</b></dt> 
<dd>recursively output menu items</dd> 
<dt><b>-v</b>, <b>--variable</b> VAR=VALUE</dt> 
<dd>assign VALUE to Info variable VAR</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-w</b>, <b>--where</b>, <b>--location</b></dt> 
<dd>print physical location of Info file</dd>
</dl>
<p>The first non-option argument, if present, is the menu entry to start from; it is searched for in all 'dir' files along INFOPATH. If it is not present, info merges all 'dir' files and shows the result. Any remaining arguments are treated as the names of menu items relative to the initial node visited.</p>
<p>For a summary of key bindings, type H within Info.</p>
<dl> 
 
<dd>Examples:</dd>
</dl>
<dl> 
<dt>info</dt> 
<dd>show top-level dir menu</dd> 
<dt>info info-stnd</dt> 
<dd>show the manual for this Info program</dd> 
<dt>info emacs</dt> 
<dd>start at emacs node from top-level dir</dd> 
<dt>info emacs buffers</dt> 
<dd>select buffers menu entry in emacs manual</dd> 
<dt>info emacs <b>-n</b> Files</dt> 
<dd>start at Files node within emacs manual</dd> 
<dt>info '(emacs)Files'</dt> 
<dd>alternative way to start at Files node</dd> 
<dt>info <b>--subnodes</b> <b>-o</b> out.txt emacs</dt> 
<dd>dump entire emacs manual to out.txt</dd> 
<dt>info <b>-f</b> ./foo.info</dt> 
<dd>show file ./foo.info, not searching dir</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Email bug reports to bug-texinfo@gnu.org, general questions and discussion to help-texinfo@gnu.org. <br/> Texinfo home page: https://www.gnu.org/software/texinfo/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>info</b> is maintained as a Texinfo manual. If the <b>info</b> program is properly installed at your site, the command</p>
<dl> 
 
<dd><b>info info</b></dd>
</dl>
<p>should give you access to the complete manual. (Or, if you have Emacs, M-x info will lead to the manual.)</p>
