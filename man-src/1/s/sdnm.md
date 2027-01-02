---
title: "sdnm(1)"
name: "sdnm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdnm/"
description: "sdnm – list symbols from object files. A part of SDCC"
---

<p>sdnm – list symbols from object files. A part of SDCC</p> <h2>SYNOPSIS</h2>
<pre><code>sdnm [option(s)] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>List symbols in [file(s)] (a.out by default). The options are:</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--debug-syms</b></dt> 
<dd>Display debugger-only symbols</dd> 
<dt><b>-A</b>, <b>--print-file-name</b></dt> 
<dd>Print name of the input file before every symbol</dd> 
<dt><b>-B</b></dt> 
<dd>Same as <b>--format</b>=<i>bsd</i></dd> 
<dt><b>-C</b>, <b>--demangle</b>[=<i>STYLE</i>] Decode low-level symbol names into user-level names</dt> 
<dd>The STYLE, if specified, can be `auto' (the default), `gnu', `lucid', `arm', `hp', `edg', `gnu-v3', `java' or `gnat'</dd> 
<dt><b>--no-demangle</b></dt> 
<dd>Do not demangle low-level symbol names</dd> 
<dt><b>-D</b>, <b>--dynamic</b></dt> 
<dd>Display dynamic symbols instead of normal symbols</dd> 
<dt><b>--defined-only</b></dt> 
<dd>Display only defined symbols</dd> 
<dt><b>-e</b></dt> 
<dd>(ignored)</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Use the output format FORMAT. FORMAT can be `bsd', `sysv' or `posix'. The default is `bsd'</dd> 
<dt><b>-g</b>, <b>--extern-only</b></dt> 
<dd>Display only external symbols</dd> 
<dt><b>-l</b>, <b>--line-numbers</b></dt> 
<dd>Use debugging information to find a filename and line number for each symbol</dd> 
<dt><b>-n</b>, <b>--numeric-sort</b></dt> 
<dd>Sort symbols numerically by address</dd> 
<dt><b>-o</b></dt> 
<dd>Same as <b>-A</b></dd> 
<dt><b>-p</b>, <b>--no-sort</b></dt> 
<dd>Do not sort the symbols</dd> 
<dt><b>-P</b>, <b>--portability</b></dt> 
<dd>Same as <b>--format</b>=<i>posix</i></dd> 
<dt><b>-r</b>, <b>--reverse-sort</b></dt> 
<dd>Reverse the sense of the sort</dd> 
<dt><b>-S</b>, <b>--print-size</b></dt> 
<dd>Print size of defined symbols</dd> 
<dt><b>-s</b>, <b>--print-armap</b></dt> 
<dd>Include index for symbols from archive members</dd> 
<dt><b>--size-sort</b></dt> 
<dd>Sort symbols by size</dd> 
<dt><b>--special-syms</b></dt> 
<dd>Include special symbols in the output</dd> 
<dt><b>--synthetic</b></dt> 
<dd>Display synthetic symbols as well</dd> 
<dt><b>-t</b>, <b>--radix</b>=<i>RADIX</i></dt> 
<dd>Use RADIX for printing symbol values</dd> 
<dt><b>--target</b>=<i>BFDNAME</i></dt> 
<dd>Specify the target object format as BFDNAME</dd> 
<dt><b>-u</b>, <b>--undefined-only</b></dt> 
<dd>Display only undefined symbols</dd> 
<dt><b>-X</b> 32_64</dt> 
<dd>(ignored)</dd> 
<dt>@FILE</dt> 
<dd>Read options from FILE</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this information</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display this program's version number</dd>
</dl>
<p>/usr/bin/sdnm: supported targets: asxxxx srec symbolsrec binary ihex</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sourceforge.net/tracker/?group_id=599@report_bugs_to@atid=100599&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Free Software Foundation, Inc. This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or (at your option) any later version. This program has absolutely no warranty.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>nm</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>nm</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info nm</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
