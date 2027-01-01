---

title: "winepath-stable(1)"
name: "winepath-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winepath-stable/"
description: "winepath – convert Unix paths to/from Win32 paths"
---

<p>winepath – convert Unix paths to/from Win32 paths</p> <h2>SYNOPSIS</h2>
<pre><code>winepath option {path}</code></pre><h2>DESCRIPTION</h2>
<p><b>winepath</b> is a tool to convert a Unix path to/from a Win32 (short/long) path compatible with its Microsoft Windows counterpart.</p>
<p>If more than one option is given then the input paths are output in all formats specified, in the order long, short, Unix, Windows. If no option is given the default output is Unix format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b>,<b> --unix</b></dt> 
<dd>converts a Windows path to a Unix path.</dd> 
<dt><b>-w</b>,<b> --windows</b></dt> 
<dd>converts a Unix path to a long Windows path.</dd> 
<dt><b>-l</b>,<b> --long</b></dt> 
<dd>converts the short Windows path of an existing file or directory to the long format.</dd> 
<dt><b>-s</b>,<b> --short</b></dt> 
<dd>converts the long Windows path of an existing file or directory to the short format.</dd> 
<dt><b>-0</b></dt> 
<dd>separate output with \0 character, instead of a newline.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>shows winepath help message and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>winepath</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
