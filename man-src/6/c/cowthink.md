---
title: "cowthink(6)"
name: "cowthink"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cowthink/"
description: "cowsay/cowthink – configurable speaking/thinking cow (and a bit more)"
---

<p>cowsay/cowthink – configurable speaking/thinking cow (and a bit more)</p> <h2>SYNOPSIS</h2>
<pre><code>cowsay [-e eye_string] [-f cowfile] [-h] [-l] [-n] [-T tongue_string] [-W column] [-bdgpstwy]</code></pre><h2>DESCRIPTION</h2>
<p><i>Cowsay</i> generates an ASCII picture of a cow saying something provided by the user. If run with no arguments, it accepts standard input, word-wraps the message given at about 40 columns, and prints the cow saying the given message on standard output.</p>
<p>To aid in the use of arbitrary messages with arbitrary whitespace, use the <b>-n</b> option. If it is specified, the given message will not be word-wrapped. This is possibly useful if you want to make the cow think or speak in figlet(6). If <b>-n</b> is specified, there must not be any command-line arguments left after all the switches have been processed.</p>
<p>The <b>-W</b> specifies roughly where the message should be wrapped. The default is equivalent to <b>-W 40</b> i.e. wrap words at or before the 40th column.</p>
<p>If any command-line arguments are left over after all switches have been processed, they become the cow's message. The program will not accept standard input for a message in this case.</p>
<p>There are several provided modes which change the appearance of the cow depending on its particular emotional/physical state. The <b>-b</b> option initiates Borg mode; <b>-d</b> causes the cow to appear dead; <b>-g</b> invokes greedy mode; <b>-p</b> causes a state of paranoia to come over the cow; <b>-s</b> makes the cow appear thoroughly stoned; <b>-t</b> yields a tired cow; <b>-w</b> is somewhat the opposite of <b>-t</b>, and initiates wired mode; <b>-y</b> brings on the cow's youthful appearance.</p>
<p>The user may specify the <b>-e</b> option to select the appearance of the cow's eyes, in which case the first two characters of the argument string <i>eye_string</i> will be used. The default eyes are 'oo'. The tongue is similarly configurable through <b>-T</b> and <i>tongue_string</i>; it must be two characters and does not appear by default. However, it does appear in the 'dead' and 'stoned' modes. Any configuration done by <b>-e</b> and <b>-T</b> will be lost if one of the provided modes is used.</p>
<p>The <b>-f</b> option specifies a particular cow picture file (``cowfile'') to use. If the cowfile spec contains '/' then it will be interpreted as a path relative to the current directory. Otherwise, cowsay will search the path specified in the <b>COWPATH</b> environment variable. To list all cowfiles on the current <b>COWPATH</b>, invoke <b>cowsay</b> with the <b>-l</b> switch.</p>
<p>If the program is invoked as <b>cowthink</b> then the cow will think its message instead of saying it.</p> <h2>COWFILE FORMAT</h2>
<p>A cowfile is made up of a simple block of <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) code, which assigns a picture of a cow to the variable <b>$the_cow</b>. Should you wish to customize the eyes or the tongue of the cow, then the variables <b>$eyes</b> and <b>$tongue</b> may be used. The trail leading up to the cow's message balloon is composed of the character(s) in the <b>$thoughts</b> variable. Any backslashes must be reduplicated to prevent interpolation. The name of a cowfile should end with <b>.cow</b>, otherwise it is assumed not to be a cowfile. Also, at-signs (``@'') must be backslashed because that is what Perl 5 expects.</p> <h2>COMPATIBILITY WITH OLDER VERSIONS</h2>
<p>What older versions? :-)</p>
<p>Version 3.x is fully backward-compatible with 2.x versions. If you're still using a 1.x version, consider upgrading. And tell me where you got the older versions, since I didn't exactly put them up for world-wide access.</p>
<p>Oh, just so you know, this manual page documents version 3.03 of cowsay.</p> <h2>ENVIRONMENT</h2>
<p>The COWPATH environment variable, if present, will be used to search for cowfiles. It contains a colon-separated list of directories, much like <b>PATH or</b> <b>MANPATH</b>. It should always contain the <b>/usr/share/cowsay/cows</b> directory, or at least a directory with a file called <b>default.cow</b> in it.</p> <h2>FILES</h2>
<p><b>/usr/share/cowsay/cows</b> holds a sample set of cowfiles. If your <b>COWPATH</b> is not explicitly set, it automatically contains this directory.</p> <h2>BUGS</h2>
<p>If there are any, please notify the author at the address below.</p> <h2>AUTHOR</h2>
<p>Tony Monroe (tony@nog.net), with suggestions from Shannon Appel (appel@CSUA.Berkeley.EDU) and contributions from Anthony Polito (aspolito@CSUA.Berkeley.EDU).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), <a href="/docs/linux/man/1-wall/">wall</a>(1), nwrite(1), figlet(6)</p>
