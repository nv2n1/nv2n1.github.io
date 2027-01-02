---
title: "multiwatch(1)"
name: "multiwatch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multiwatch/"
description: "multiwatch – forks and watches multiple instances of a program in the same environment"
---

<p>multiwatch – forks and watches multiple instances of a program in the same environment</p> <h2>SYNOPSIS</h2>
<p>multiwatch [options] -- &lt;application&gt; [app arguments]</p><p>multiwatch -v</p><p>multiwatch --help | -?</p><h2>DESCRIPTION</h2>
<p><i>multiwatch</i> is used to fork and watch multiple FastCGI backends.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --forks=children</b></dt> 
<dd>Number of children to fork and watch (default 1)</dd> 
<dt><b>-r, --retry=retries</b></dt> 
<dd>Number of retries to fork a single child (default 3)</dd> 
<dt><b>-t, --timeout=msecs</b></dt> 
<dd>Retry timeout in ms; if the child dies after the timeout the retry counter is reset (default 10000 ms = 10 s)</dd> 
<dt><b>-s, --signal=signame</b></dt> 
<dd>Signal to send to children to signal 'graceful' termination (HUP,INT,QUIT,TERM,USR1,USR2, default is USR1)</dd> 
<dt><b>-?, --help</b></dt> 
<dd>General usage instructions</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>SIGNAL HANDLING</h2>
<p>multiwatch will forward the signal USR2; if it receives HUP,INT,QUIT,TERM or USR1, it will send the signal from --signal to the children; if it receives another signal from that group, it will forward the signal again.</p>
<p>A signal of the group HUP,INT,QUIT,TERM and USR1 tells multiwatch to go into &quot;shutdown&quot; mode, so it won't restart children after receiving it.</p> <h2>EXAMPLE</h2>
<dl> 
<dt>Spawn 2 rails instances on the same FastCGI socket (and supervise them):</dt> 

</dl>
<p><b>spawn-fcgi -s /tmp/fastcgi-rails.sock -n -- /usr/bin/multiwatch -f 2 /home/rails/public/dispatch.fcgi</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-spawn-fcgi/">spawn-fcgi</a>(1)</p> <h2>AUTHOR</h2>
<p>Stefan Buehler &lt;source@stbuehler.de&gt;.</p>
