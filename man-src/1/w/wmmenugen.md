---
title: "wmmenugen(1)"
name: "wmmenugen"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmmenugen/"
description: "wmmenugen – Window Maker PropList menu generator"
---

<p><b>wmmenugen</b> - Window Maker PropList menu generator</p> <h2>SYNOPSIS</h2>
<pre><code>wmmenugen [options...] -parser=&lt;name&gt; fspec [fspec...] [-parser=&lt;name&gt; fspec [fspec...]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmmenugen</b> generates a menu in the <i>PropList</i> format for Window Maker from the input file <i>fspec</i>. In the case where <i>fspec</i> is a directory instead of a file, then <b>wmmenugen</b> will read all the files present in the hierarchy of this directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>-parser</b></dt> 
<dd>specify the format of the file to be parsed</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>PARSERS</h2>
<p><b>wmmenugen</b> supports these file formats for input files:</p>
<dl> 
<dt><i>wmconfig</i></dt> 
<dd>the format of the menu generation tool for X of the same name</dd> 
<dt><i>xdg</i></dt> 
<dd>the format of the menu specification as defined by the <i>FreeDesktop</i> standard, currently at version 1.1</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The exit status from the <b>wmmenugen</b> command provides information for the caller:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>when the <i>PropList</i> menu was successfully generated on <i>stdout</i>.</dd> 
<dt><b>1</b></dt> 
<dd>when a <i>fspec</i> caused a problem (non readable file, ...)</dd> 
<dt><b>2</b></dt> 
<dd>the arguments of the command line where not recognised</dd> 
<dt><b>3</b></dt> 
<dd>the program met an unexpected menu structure; you probably want to look at the section <b>BUGS</b> below.</dd>
</dl> <h2>BUGS</h2>
<p>If you get the exit status <b>3</b> with the unclear error message about <i>unprocessed levels on the stack</i>, you encountered a limitation of <b>wmmenugen</b>. It would be a good idea to prepare an archive with the files incriminated and submit them to the mailing list (wmaker-dev@googlegroups.com) with you command line, so the team can work on improving the behaviour of the program on this case.</p> <h2>SEE ALSO</h2>
<p><b>wmgenmenu</b>(1), the tool to generate a default menu</p>
<p>the <i>Wmconfig</i> program can be found at: &lt;http://www.arrishq.net/index.html&gt;</p>
<p>the <i>xdg</i> specification can be found at: &lt;http://standards.freedesktop.org/menu-spec/menu-spec-1.1.html&gt;</p> <h2>AUTHOR</h2>
<p>wmmenugen is a part of Window Maker. It was written by Tamas TEVESZ.</p>
<p>This manpage was written by Rodolfo García Peñas (kix) for the Debian GNU/Linux system (but may be used by others).</p>
