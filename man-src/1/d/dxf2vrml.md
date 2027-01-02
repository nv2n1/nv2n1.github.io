---
title: "dxf2vrml(1)"
name: "dxf2vrml"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dxf2vrml/"
description: "dxf2vrml – program to convert .dxf formatted 3-D datasets to .VRML format."
---

<p>dxf2vrml – program to convert .dxf formatted 3-D datasets to .VRML format.</p> <h2>SYNOPSIS</h2>
<pre><code>dxf2vrml [infile][-ooutfile][-emaxerr][-f][-l]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dxf2vrml</b> command. (default infile is stdin, default outfile is stdout) This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>dxf2vrml</b> is a program that...</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>infile</b></dt> 
<dd>default infile is stdin</dd> 
<dt><b>-o outfile,</b></dt> 
<dd>default outfile is stdout</dd> 
<dt><b>-e,</b></dt> 
<dd>Maximum error when tessellating curves</dd> 
<dt><b>-f,</b></dt> 
<dd>Respect the $FILLMODE header variable</dd> 
<dt><b>-vrml2,</b></dt> 
<dd>Write as vrml2. Default is vrml1</dd> 
<dt><b>-l,</b></dt> 
<dd>Use layer color, ignore the color index</dd> 
<dt><b>-s,</b></dt> 
<dd>Set sub parameter</dd> 
<dt><b>-h,</b></dt> 
<dd>Show usage.</dd>
</dl> <h2>SEE ALSO</h2>
<p>files in: <b>/usr/share/doc/libdime/,</b> <b>/usr/share/doc/libdime-dev/.</b> <br/> The programs are documented fully by <i>http://www.coin3d.org/lib/dime/</i>, available via the Internet.</p> <h2>AUTHOR</h2>
<p>This manual page was written by A. Maitland Bottoms &lt;bottoms@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
