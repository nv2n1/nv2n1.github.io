---
title: "lu-sh(1)"
name: "lu-sh"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lu-sh/"
description: "lu-sh – a license utility shell"
---

<p>lu-sh – a license utility shell</p> <h2>SYNOPSIS</h2>
<pre><code>lu-sh [OPTION...] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>lu-sh is a license utility shell used to add copyright and license notices to source code files and PNG files. The commands that lu-sh recognizes are the same commands that the <b>licensing</b> program provides. lu-sh is an extended bash shell, with an alias for each of the licensing commands.</p>
<p>The effect is that <b>boilerplate foo.c</b> in the lu-sh shell is equivalent to typing <b>licensing boilerplate foo.c</b> in the system shell.</p>
<p>The available commands are:</p>
<dl> 
 
<dd>notice: A simple script to write license notices to files.</dd> 
 
<dd>boilerplate: Show or remove the boilerplate text at the top of a file.</dd> 
 
<dd>help: Show some explanatory text for commands.</dd> 
 
<dd>warranty: Show a disclaimer on use of this program.</dd> 
 
<dd>welcome: Show the greeting.</dd> 
 
<dd>copyright: Add or modify copyright notices in the working boilerplate.</dd> 
 
<dd>cbb: Count boilerplate blocks in a file.</dd> 
 
<dd>comment: Create a comment block out of some arbitrary text.</dd> 
 
<dd>uncomment: Remove comment delimiters but leave the comment text.</dd> 
 
<dd>prepend: Put one file onto the start of another.</dd> 
 
<dd>choose: Pick license and comment style for the working boilerplate.</dd> 
 
<dd>top: Add or modify the top line of the working boilerplate.</dd> 
 
<dd>project: Add a project name to the current working boilerplate.</dd> 
 
<dd>preview: Show the current working boilerplate.</dd> 
 
<dd>apply: Prepend the current working boilerplate to a file.</dd> 
 
<dd>new-boilerplate: Clear the current working boilerplate.</dd> 
 
<dd>extra: Add or modify the pre-license text of the working boilerplate.</dd> 
 
<dd>png-boilerplate: Show or remove the comment in a png file.</dd> 
 
<dd>png-apply: Put the current working boilerplate into a PNG file.  </dd>
</dl>
<p>Some of the commands modify the current working boilerplate and some do not. The prompt will change to reflect the currently selected commenting style, and the currently selected license.</p>
 <h2>EXAMPLES</h2>
<p>This example puts a copyright and a GNU GPL notice in foo.c:</p>

<dl> 
 
<dd><b>licensing&gt; echo &quot;foo&quot; &gt; foo.c</b> <br/> <b>licensing&gt; choose gpl</b> <br/> Selected. <br/> <b>gplv3+&gt; choose c</b> <br/> Selected. <br/> <b>/* gplv3+ */&gt; copyright Yoyodyne Inc. 2005-2013 -a</b> <br/> Copyright (C) 2005-2013 Yoyodyne Inc. <br/> Added. <br/> <b>/* gplv3+ */&gt; apply foo.c</b> <br/> apply: foo.c -&gt; Boilerplate added. <br/> <b>/* gplv3+ */&gt;</b>  </dd>
</dl> <h2>OPTIONS</h2>
<p>The options are the same as the bash shell.</p>
 <h2>FILES</h2>
<p><b>~/.lu-shrc</b> - bash initialization file. <br/> Various files are kept in <b>~/.licenseutils/.</b></p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://sv.nongnu.org/bugs/?group=licenseutils&gt;.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>lu-sh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lu-sh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info licenseutils</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
