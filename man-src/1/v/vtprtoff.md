---
title: "vtprtoff(1)"
name: "vtprtoff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vtprtoff/"
description: "vtprtoff,vtprton – turn off or on printer attached to local terminal"
---

<p>vtprtoff,vtprton – turn off or on printer attached to local terminal</p> <h2>SYNOPSIS</h2>
<p>vtprtoff [ -dDeEhlqQNtvw ] [ -L vtprintcap ] [ -T termtype ] [ -V device ]</p><p>vtprton [ -dDeEhlqQNtvw ] [ -L vtprintcap ] [ -T termtype ] [ -V device ]</p><h2>DESCRIPTION</h2>
<p><b>vtprtoff</b> is a simple program that turns off (or on) redirection of ASCII text to a printer connected to a terminal or terminal emulator. It uses terminal escape sequences to achieve this end.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Use the tty device file instead of stdout for output. This is defined as <b>/dev/tty</b> on this system. (This is operating system specific and may vary from system to system.)</dd> 
<dt><b>-D</b></dt> 
<dd>Use the stdout stream for output, rather than a tty device file.</dd> 
<dt><b>-e</b></dt> 
<dd>Forces <b>vtprtoff</b> to ignore the TERM environment variable and use the builtin control codes instead.</dd> 
<dt><b>-E</b></dt> 
<dd>Undoes the effect of the <b>-e</b> option, which allows <b>vtprtoff</b> to attempt to find an entry in <b>/etc/vtprintcap</b> for the TERM value and use the corresponding control codes.</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a simple usage message.</dd> 
<dt><b>-l</b></dt> 
<dd>Print out the license agreement.</dd> 
<dt><b>-L</b><i> vtprintcap</i></dt> 
<dd>Specifies an alternate file to use instead of <b>/etc/vtprintcap</b>.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Suppress various status messages from being displayed.</dd> 
<dt><b>-Q</b></dt> 
<dd>Cancels the effect of the <b>-q</b> option, allowing normal progress reporting to occur.</dd> 
<dt><b>-t</b></dt> 
<dd>Force the use of the TERM variable to perform a look up of the control sequences to be used in <b>/etc/vtprintcap</b>. If an entry in that file can't be found, <b>vtprtoff</b> will abort with an error.</dd> 
<dt><b>-T</b><i> termtype</i></dt> 
<dd>Use the value of <i>termtype</i> instead of the value of the TERM environment variable when performing lookups in <b>/etc/vtprintcap</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-V</b><i> device</i></dt> 
<dd>Specifies an alternate device file instead of <b>/dev/tty</b> to use.</dd> 
<dt><b>-w</b></dt> 
<dd>Display important warranty waiver information. NO WARRANTY!</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TERM</dt> 
<dd>the type of the terminal <b>vtprtoff</b> will assume is being used.</dd> 
<dt>VTPRINT</dt> 
<dd>string of options to be used by <b>vtprtoff.</b></dd>
</dl> <h2>AUTHOR</h2>
<p><b>vtprtoff</b> was written by Garrett D'Amore, on June 5, 1994 and last modified on October 25, 1994. It is heavily derived from a similar program, called <b>lprint,</b> by the same author. He can be reached via Internet e-mail at garrett@sciences.sdsu.edu.</p> <h2>DISTRIBUTION</h2>
<p>The latest version of <b>vtprtoff</b> is available as part of the <b>vtprint</b> package, and can be obtained by anonymous ftp at ftp.sdsu.edu in the <b>/pub/vtprint</b> directory. Please read the <b>INDEX</b> and <b>README</b> files before downloading.</p>
<p>If you do not have ftp availability, then you can request a uuencoded copy of <b>vtprint</b> be sent to you via e-mail from the author. The author is also willing to make other arrangements as needed, within certain limitations.</p> <h2>COPYRIGHT</h2>
<p><b>vtprtoff</b> is copyrighted 1994, by Garrett D'Amore. It may be freely redistributed or modified, so long as this and any other copyright notices are included in their original form with the program. The user is granted the right to use this program without limitation.</p> <h2>DISCLAIMER</h2>
<p><b>vtprtoff</b> is provided WITHOUT WARRANTY. The user agrees to indemnify the author from any claims of damage or loss arising from the use of or inability to use this program. In other words, USE AT YOUR OWN RISK!</p> <h2>FILES</h2>
<p><b>/etc/vtprintcap</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lpr/">lpr</a>(1), </b> <b>vtprint(1), </b> <b>vtprintcap(5)</b></p>
