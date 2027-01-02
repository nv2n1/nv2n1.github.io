---
title: "vtprintcap(5)"
name: "vtprintcap"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vtprintcap/"
description: "vtprintcap – database of terminal printer control codes"
---

<p>vtprintcap – database of terminal printer control codes</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/vtprintcap</code></pre><h2>DESCRIPTION</h2>
<p><b>vtprintcap</b> is a simple flat file database containing a list of the names of various terminals and the codes those terminals use to start and stop an attached printer (media hard copy). This database is used by <b>vtprint</b>(1) and related programs.</p>
<p>Each entry is composed of three lines. The first line is a comma-delimited list of names which may be used to reference this entry. The second line the sequence of characters used by the terminal to turn on an attached hard copy device and redirect output to that device. The third line contains the sequence of characters used to turn the device off and restore normal output to the screen.</p>
<p>An entry must have all three lines to be considered valid. Currently no comment lines are permitted to exist between these lines: such lines would be interpreted as the printer control codes themselves!</p>
<p>The rules for selecting a terminal name are simple: you must follow the same rules as for <b>/etc/termcap</b>(5) names. Terminal names should be entered in <b>/etc/vtprintcap</b> with exactly the same names as are in <b>/etc/termcap</b>.</p>
<p>The control code strings in the second and third lines of an entry are governed as follows: ANSI C style escapes for character constants (e.g. \n for newline) are permitted, constant strings are permitted, and quotes may be used to as delimiters in the string. (This is useful if you wish you use a digit immediately following a numeric escape. For example, ESC-5 should be represented as \033&quot;5&quot; to avoid confusion in with \335. In general, the rules outlined for ANSI constant escaping are enforced.</p>
<p>Additionally, <b>/etc/vtprintcap</b> may contain comment lines, which are indicated by placing a hash mark (#) in the first column of the line. Remember however that entries must <i>not</i> be broken up by comment lines!</p> <h2>EXAMPLE</h2>
<p>Here is a sample entry common to DEC vt100 and vt102 terminals:</p>
<dl> 
 
<dd># Sample vtprintcap entry for vt100 &amp; vt102 terminals <br/> vt100, vt102 <br/> \033[5i <br/> \033[4i</dd>
</dl>
<p>This entry would be used whenever the user's TERM environment variable was set to &quot;vt102&quot; or &quot;vt100&quot;, using ESC [5i and ESC [4i as the printer control codes to turn a printer on and off, respectively.</p> <h2>DISTRIBUTION</h2>
<p><b>vtprintcap</b> is part of the <b>vtprint</b> package, which can be obtained by anonymous ftp at ftp.sdsu.edu in the <b>/pub/vtprint</b> directory. Please read the <b>INDEX</b> and <b>README</b> files before downloading.</p>
<p>If you do not have ftp availability, then you can request a uuencoded copy of <b>vtprint</b> be sent to you via e-mail from the author. The author is also willing to make other arrangements as needed, within certain limitations.</p> <h2>FILES</h2>
<p><b>/etc/termcap</b> <br/> <b>/etc/vtprintcap</b></p> <h2>BUGS</h2>
<p><b>vtprintcap</b> handling code currently could get confused if a printer control code is exactly the same as the name of a terminal, or contained the name of a terminal delimited by commas. As this is very unlikely to every occur, it shouldn't be a problem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-termcap/">termcap</a>(5)</b> <b>vtprint(1)</b></p>
