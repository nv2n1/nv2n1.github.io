---
title: "gitfm(1)"
name: "gitfm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitfm/"
description: "gitfm – GNU Interactive Tools File Manager"
---

<p>gitfm – GNU Interactive Tools File Manager</p> <h2>SYNTAX</h2>
<p><i>gitfm</i> [options] [path1] [path2]</p>
 <h2>DESCRIPTION</h2>
<p><i>gitfm</i> is a <b>file system browser</b> with some shell facilities which was designed to make your work easier and more efficient.</p>
<p>The GNUIT package also contains <i>gitps,</i> an interactive process viewer/killer and <i>gitview,</i> a hex/ascii file viewer.</p>

<p>More extensive documentation on <i>gitfm</i> and the other <b>gnuit</b> tools is available in info format, try <i>'info gnuit'.</i></p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-c</b></dt> 
<dd>Use ANSI colours.</dd> 
<dt><b>-b</b></dt> 
<dd>Don't use ANSI colours.</dd> 
<dt><b>-l</b></dt> 
<dd>Don't use last screen character.</dd> 
<dt><b>-p</b></dt> 
<dd>Output the final path on exit  </dd>
</dl> <h2>NOTE</h2>
<p>The main configuration file of the <i>GNUIT</i> package is <b>gnuitrc.TERM</b> where <b>TERM</b> is the value of the environment variable <b></b>'<b>TERM</b>' e.g for Linux console your environment contains something like <b></b>'<b>TERM=linux</b>' so the configuration file name is <b>gnuitrc.linux</b>. You can (and should) have a configuration file for each terminal type you use. If you customise git, the version of the config file in your home directory should have a leading &quot;.&quot;, eg <b>.gnuitrc.linux</b>.</p>
 <h2>FILE-SYSTEM BROWSER</h2>
<p><i>gitfm</i> is made of two panels. The left one and the right one. Each one contains a file system directory. You can browse the directory tree with the usual cursor keys and pressing <b>ENTER</b> when you want to enter or leave a directory. You may change the panels by pressing <b>TAB</b>. See also <b>BUILT-IN COMMANDS</b>.</p>
 <h2>INPUT LINE</h2>
<p>Under the two panels there is a shell like input line which you can use to type normal shell commands. The input line supports unlimited characters and keeps a history of the typed commands. gitfm uses the GNU history library for that. See also <b>BUILT-IN COMMANDS</b>.</p>
 <h2>WARNINGS AND ERRORS REPORTING</h2>
<p>Under the input line there is a status bar. You can see there the status of the currently executed command, the warnings and errors and you will be prompted if a decision has to be taken.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-termcap/">termcap</a>(5) <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) <a href="/docs/linux/man/1-sh/">sh</a>(1) <a href="/docs/linux/man/1-ps/">ps</a>(1) <a href="/docs/linux/man/8-mount/">mount</a>(8) <a href="/docs/linux/man/8-umount/">umount</a>(8) gitps(1) gitview(1) gitaction(1) gitmount(1) gitkeys(1) gitrgrep(1) gitunpack(1)</p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
