---
title: "modeline2fb(1)"
name: "modeline2fb"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modeline2fb/"
description: "modeline2fb – simple modeline to fb.modes translator"
---

<p>modeline2fb – simple modeline to fb.modes translator</p> <h2>SYNOPSIS</h2>
<pre><code>modeline2fb [OPTION] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p><i>Modeline2fb</i> is a simple Perl script that converts XF86Config-style modelines to options suitable for a fb.modes file.</p>
<p>Note that only one option can be successfully enabled at any particular time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--depth</b> <i>depth</i></dt> 
<dd>Use the given display depth (default is 8).</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Print out a help screen and exit.</dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt><b>-r</b> <b>--rounding</b> <i>div</i></dt> 
<dd>Sets the vxres divisor (default is 128).</dd> 
<dt><b>-x</b> <b>--vxres</b> <i>X,X,X,...</i></dt> 
<dd>Sets extra vxres values.</dd>
</dl>
<p>[<i>FILES</i>] refers to one or more XF86Config files. Note that all modelines must be in single-line format. If no files are given on the command line, this program reads from standard in. This program will also write to standard out.</p> <h2>EXAMPLE</h2>
<p>modeline2fb -d 16 /etc/X11/XF86Config</p> <h2>SEE ALSO</h2>
<p><b>fb.modes(5),</b> <b>XF86Config(5)</b></p> <h2>AUTHOR</h2>
<p>This manual page is a quick write-up for Debian done by Kevin Kreamer &lt;kkreamer@etherhogz.org&gt;.</p>
