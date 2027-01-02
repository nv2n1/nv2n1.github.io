---
title: "filterm(1)"
name: "filterm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filterm/"
description: "filterm – filter terminal input and/or output"
---

<p>filterm – filter terminal input and/or output</p> <h2>SYNOPSIS</h2>
<pre><code>filterm INPUT OUTPUT [COMMAND [ARGS]]</code></pre><h2>DESCRIPTION</h2>
<p>Execute the specified <i>COMMAND</i> (default is the shell), filtering terminal input and/or output.</p>
<p>It can help e.g. when our terminal is unable to display non-ASCII characters or to enter them from the keyboard. It also makes writing various terminal filters easier.</p>
<p><i>INPUT</i> and <i>OUTPUT</i> are names of konwert's filters - they are passed as the first argument to the <b>konwert</b>(1) program. <b>filterm -</b> <i>OUTPUT</i> filters only output, and <b>filterm</b> <i>INPUT</i> <b>-</b> only input.</p>
<p>The command <b>-</b> executes the shell as a login shell.</p>
<p>It differs from <b>konwert</b> <i>INPUT</i> <b>|</b> <i>COMMAND</i> <b>|</b> <b>konwert</b> <i>OUTPUT</i> in that the command is executed on a pseudo-terminal, so full-screen programs work correctly.</p>
<p>The filters have to output the characters as soon as they receive all necessary input, without buffering. <b>trs</b>(1) scripts are OK, but <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) or <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) or <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1) scripts are not. In C you may use <b>read()</b>, <b>getchar()</b>, <b>fread()</b>, and <b>write()</b>, but <b>putchar()</b> and <b>fwrite()</b> only together with <b>fflush(stdout)</b>. In C++: <b>cin.get()</b>, <b>cout.put()</b>, and <b>cout &lt;&lt;</b>. In perl: <b>sysread</b>, <b>getc</b>, <b>read</b>, and <b>syswrite</b>, but <b>print</b> only with <b>$| = 1</b>.</p>
<p>The input filter will have set the environment variable <b>FILTERM=in</b>, and the output one - <b>FILTERM=out</b>. This way some filters can slightly alter their behaviour when working for filterm.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>FILTERS FOR FILTERM</h2>
<p>See <b>konwert</b>(1). Additionally the following konwert's filters are designed only for filterm:</p>
<dl> 
<dt><b>tyldy</b> (input)</dt> 
<dd>Polish <i>~a~c~e~l~n~o~s~x~z</i></dd> 
<dt><b>lewyap</b> (input)</dt> 
<dd>Polish <i>`a`c`e`l`n`o`s`x`z</i></dd> 
<dt><b>boldpl</b> (output)</dt> 
<dd>ASCII with Polish letters shown as bold.</dd> 
<dt><b>pinectrlchars</b> (output)</dt> 
<dd>Replaces the characters <i>128..159</i> shown by the Pine (or another program) as <i>^À..^ß</i> back to the real <i>128..159</i>.</dd> 
<dt><b>512bold</b> (output)</dt> 
<dd>Changes the mapping of colors in 512-character mode, which restricts the number of colors to eight. The palette is dynamically changed to contain the eight most recently used colors. When more colors are used at once, some of them display incorrectly.</dd> 
<dt><b>512bold1</b> (output)</dt> 
<dd>Changes the mapping of colors in 512-character mode. Instead of ignoring the intensity, the following colors are available: black, red, green, white, blue, light magenta, light cyan, light gray; others are substituted with approximations. This gives better effect, allowing to show the intensity, with the side-effect of belying the hue of some colors.</dd> 
<dt><b>kbdmacros</b> (input)</dt> 
<dd>Keyboard macros. A sequence of keys can be recorded with <b>Esc Ctrl-A</b> <i>SEQUENCE</i> <b>Esc Ctrl-E</b> <i>SHORTCUT</i> - after which, if you press the <i>SHORTCUT</i>, the <i>SEQUENCE</i> will be generated instead. Later such assignment can be deleted with <b>Esc Ctrl-A Esc Ctrl-E</b> <i>SHORTCUT</i> <b>Esc</b> <b>Ctrl-E</b>. Instead of <b>Esc Ctrl-</b> you often may press <b>Ctrl-Alt-</b>. The defined shortcuts, together with the above redefinable key combinations used to define them, are stored in the <i>~/.kbdmacros</i> file. Note: when you redefine a sequence, all its prefixes will not be passed through immediately, but wait until it can be unambiguously told which sequence was actually input. This includes escape sequences representing some extended keys.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>konwert</b>(1)</p> <h2>BUGS</h2>
<p>512bold filter is not perfect. Some escape sequences may be emulated incorrectly. Additionally, colors changed in multiple steps or not used unnecessarily allocate some of the eight colors.</p> <h2>COPYRIGHT</h2>
<p>filterm filters terminal input and/or output. It forms part of the konwert package.</p>
<p>Copyright (c) 1998 Marcin 'Qrczak' Kowalczyk</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>AUTHOR</h2>
<pre> __(&quot;&lt;   Marcin Kowalczyk * qrczak@knm.org.pl http://qrczak.home.ml.org/
 \__/       GCS/M d- s+:-- a21 C+++&gt;+++$ UL++&gt;++++$ P+++ L++&gt;++++$ E-&gt;++
  ^^                W++ N+++ o? K? w(---) O? M- V? PS-- PE++ Y? PGP-&gt;+ t
QRCZAK                  5? X- R tv-- b+&gt;++ DI D- G+ e&gt;++++ h! r--%&gt;++ y-</pre>
