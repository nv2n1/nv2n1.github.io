---
title: "netris-sample-robot(6)"
name: "netris-sample-robot"
section: "6"
letter: "n"
url: "/docs/linux/man/6-netris-sample-robot/"
description: "netris-sample-robot – sample robot for netris"
---

<p>netris-sample-robot – sample robot for netris</p> <h2>SYNOPSIS</h2>
<pre><code>netris-sample-robot [-l]</code></pre><h2>DESCRIPTION</h2>
<p>The netris-sample-robot is a sample implementation of the robot protocol. It plays quite well but isn't too hard to beat. The robot should be started from netris with the option <b>-r</b> to connect or wait for another player to join. You can also let two robots play against each other in that way, if you like.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Writes some log information into the file <b>log</b> in the current working directory. If it can't it bails out.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>To start the netris-sample-robot waiting for another connection with logfile use the following line:</dt> 
<dd>netris -w -r 'netris-sample-robot -l'</dd>
</dl>
<p>You then just have to start netris somewhere else which connects to that robot.</p>
 <h2>SEE ALSO</h2>
<p><b>netris</b>(6)</p>
 <h2>BUGS</h2>
<p>One known bug of the netris-sample-robot is that it hangs quite often. This was already filed as a bugreport against the package so please refrain from doing so again. If you have an idea why this happens or know a solution how to fix it feel free to mail us.</p>
 <h2>AUTHORS</h2>
<p>Netris was written by Mark H. Weaver &lt;mhw@netris.org&gt;.</p>
<p>This manual page was written by Rhonda D'Vine &lt;rhonda@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
