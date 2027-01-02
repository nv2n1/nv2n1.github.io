---
title: "txt2gcal(1)"
name: "txt2gcal"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txt2gcal/"
description: "Txt2gcal – creates a verbatim Gcal resource file from a text file."
---

<p>Txt2gcal – creates a verbatim Gcal resource file from a text file.</p> <h2>SYNOPSIS</h2>
<pre><code>txt2gcal [--help | --version] | [Text-file | -] [Date-part]</code></pre><h2>DESCRIPTION</h2>
<p><b>Txt2gcal</b> is a program which creates a verbatim Gcal resource file from a text file. If no <i>text-file</i> argument is given or/but a single <i>`-'</i> character, the program reads and processes all input received from the standard input channel. If no <i>date-part</i> argument is given, <b>Txt2gcal</b> creates a <b>0</b> for the date part. All results are always shown on the standard output channel. An exit status of 0 means all processing is successfully done, any other value means an error has occurred.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a usage message listing all available options, then exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number, then exit successfully.</dd>
</dl> <h2>COPYRIGHT</h2><p><b>Txt2gcal</b> Copyright (c) 1996, 1997, 2000 Thomas Esken</p>
<p>This software doesn't claim completeness, correctness or usability. On principle I will not be liable for any damages or losses (implicit or explicit), which result from using or handling my software. If you use this software, you agree without any exception to this agreement, which binds you <i>LEGALLY !!</i></p>
<p><b>Txt2cal</b> is free software and distributed under the terms of the `GNU General Public License'; published by the `Free Software Foundation'; version 2 or (at your option) any later version.</p>
<p>Any suggestions, improvements, extensions, bug reports, donations, proposals for contract work, and so forth are welcome! If you like this tool, I'd appreciate a <i>postcard</i> from you!</p>
<p>Enjoy it =8^)</p> <h2>AUTHOR</h2><pre>------------------------oOO      \\\_''/      OOo---------------------------
Thomas Esken               O     (/o-o\)     O  eMail: esken@gmx.net
Im Hagenfeld 84                 ((  ^  ))       Phone: +49 251 232585
D-48147 Muenster; Germany    \____) ~ (____/    MotD : 2old2live, 2young2die</pre> <h2>SEE ALSO</h2>
<p>gcal(1), tcal(1), gcal2txt(1).</p>
