---
title: "tcal(1)"
name: "tcal"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcal/"
description: "Tcal – runs the Gcal program with the date of tomorrow's day."
---

<p>Tcal – runs the Gcal program with the date of tomorrow's day.</p> <h2>SYNOPSIS</h2>
<pre><code>tcal [--help | --version] | [--shift=[+|-]number] [Argument...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Tcal</b> is a program which runs <b>gcal</b> with a date set one day ahead (equivalent the <b>--shift=<i>1</i></b> option). All given <i>arguments</i> are passed unmodified to the Gcal program. If the Gcal program shall be called with another date than tomorrow's date, this desired date can be selected by using the <b>--shift=<i>[</i><b>+</b><i>|</i><b>-</b><i>]number</i></b> option, in which [<b>+</b><i>|</i><b>-</b><i>]number</i> is the distance of days the desired date is distant from the actual date (works only for Gregorian years). The <b>--shift</b> option must be given before all other <i>arguments</i> which are passed to the Gcal program. An exit status of 0 means all processing is successfully done, any other value means an error has occurred.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a usage message listing all available options, then exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number, then exit successfully.</dd> 
<dt><b>--shift=<i>[</i><b>+</b><i>|</i><b>-</b><i>]number</i></b></dt> 
<dd>Define the displacement in [<b>+</b><i>|</i><b>-</b><i>]number</i> days the desired date is distant from the actual date.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GCALPROG</dt> 
<dd>The <i>GCALPROG</i> environment variable contains the file name of the executable Gcal program, which is used by <b>Tcal</b> to call Gcal. This takes precedence over the file name `<b>gcal</b><i>',</i> which is burned-in during the compilation step of <b>tcal</b><i>.</i></dd>
</dl> <h2>COPYRIGHT</h2><p><b>Tcal</b> Copyright (c) 1995, 96, 1997, 2000 Thomas Esken</p>
<p>This software doesn't claim completeness, correctness or usability. On principle I will not be liable for any damages or losses (implicit or explicit), which result from using or handling my software. If you use this software, you agree without any exception to this agreement, which binds you <i>LEGALLY !!</i></p>
<p><b>Tcal</b> is free software and distributed under the terms of the `GNU General Public License'; published by the `Free Software Foundation'; version 2 or (at your option) any later version.</p>
<p>Any suggestions, improvements, extensions, bug reports, donations, proposals for contract work, and so forth are welcome! If you like this tool, I'd appreciate a <i>postcard</i> from you!</p>
<p>Enjoy it =8^)</p> <h2>AUTHOR</h2><pre>------------------------oOO      \\\_''/      OOo---------------------------
Thomas Esken               O     (/o-o\)     O  eMail: esken@gmx.net
Im Hagenfeld 84                 ((  ^  ))       Phone: +49 251 232585
D-48147 Muenster; Germany    \____) ~ (____/    MotD : 2old2live, 2young2die</pre> <h2>SEE ALSO</h2>
<p>gcal(1), txt2gcal(1), gcal2txt(1).</p>
