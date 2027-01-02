---
title: "win(1)"
name: "win"
section: "1"
letter: "w"
url: "/docs/linux/man/1-win/"
description: "win – Terminal emulator"
---

<p>win – Terminal emulator</p> <h2>SYNOPSIS</h2>
<pre><code>win [-v] [-t name] [command [argument ...]] address</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>If the <b>-v</b> option is present, <i>win</i> prints its version number and date and exits.</dd> 
<dt><b>-t</b><i>name</i></dt> 
<dd>If the <b>-t</b> option is present, win uses <i>+name</i> as the final part of the tag name of its window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>win</i> must be able to connect to a running <i>wily</i>(1). <i>win</i> attaches to a window. If the <b>-t</b> option is present, the final part of the tag name is <i>name</i>. If <i>command</i> is present, the final part of the tag name is <i>+command</i>. Otherwise, the final part of the tag name is <i>+win</i>. The first part of the tag name is the current working directory.</p>
<p>win runs a program in a child process. The child process is the leader of a process group and is connected to <i>win</i> by a pseudo-terminal. If <i>command</i> is specified, the child process runs</p>
 <pre>$SHELL -c 'command argument ...'</pre><p><br/>
otherwise it runs</p> <pre>$SHELL -i</pre><p><br/>
If SHELL is not found in the environment, <i>/bin/sh</i> is used.</p><p>TERM=win is placed in the environment of the running program.</p>
<p>Output from the running command appears in the window. The point after the last output from the running command is known as the output point. Further output from the running command appears just before the output point. The output point is initially at the end of the window.</p>
<p>Normal wily editing commands work in the window. When a newline, interrupt character, or end-of-file character is created after the output point, the text between the output point and the last newline, interrupt character, or end-of-file character in the window (inclusive) is passed to the running program as input.</p>
<p>The interrupt character is control-C and the end-of-file character is control-D. The pseudo-terminal initially is configured so that these are recognized with their normal meanings.</p>
<p>The B2 commands beginning with the |, &lt;, or &gt; characters or an upper case letter are executed normally by wily. Other B2 are first terminated with a newline, if they are not already, and are then appended to the buffer (and thereafter passed to the running program).</p> <h2>RETURNS</h2>
<p><i>win</i> returns zero if it is able to successfully create the child process, otherwise it returns non-zero.</p> <h2>EXAMPLES</h2>
<p>Run a terminal emulator within wily</p>
 <pre>win</pre><p>Run FTP within wily</p>
 <pre>win ftp</pre><p>Run rlogin within wily</p>
 <pre>win -t host.domain rlogin -8 host.domain</pre><h2>SEE ALSO</h2>
<p><i>wily</i>(1) <i>Tag</i>(1) <i><a href="/docs/linux/man/1-man/">Man</a></i>(1)</p> <h2>BUGS</h2>
<p><i>win</i> doesn't follow changes to the terminal attributes. In particular, there is no way to stop echoing or to change its concept of the interrupt and eof characters.</p>
<p><i>rlogin</i> seems to need -8 and, annoyingly, sets echo and onlcr. The latter can be fixed in your .rcrc:</p>
 <pre>if ( ~ $TERM win ) {
    stty -echo -onlcr
}</pre><p><i>win</i> doesn't follow changes to the terminal attributes. In particular, there is no way to stop echoing or to change its concept of the interrupt and eof characters.</p>
<p>WEdestroy messages aren't yet passed by wily. Thus, Del and Delcol can delete the window yet leave win running.</p>
<p>There is a race condition; the user can press newline and then delete text before win has a chance to read it.</p> <h2>AUTHOR</h2>
<p><i>win</i> was originally written by Gary Capell (gary@cs.su.oz.au). Alan Watson (alan@oldp.nmsu.edu) rewrote it and added support for arguments, pseudo-terminals instead of pipes, and execution of certain B2 commands by wily. The pseudo-terminal support in 9term, written by Matty Farrow (matty@cs.su.oz.au), was a great help.</p>
