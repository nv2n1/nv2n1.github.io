---
title: "argv0(1)"
name: "argv0"
section: "1"
letter: "a"
url: "/docs/linux/man/1-argv0/"
description: "argv0 – runs a program with a specified 0th argument."
---

<p>argv0 – runs a program with a specified 0th argument.</p> <h2>SYNOPSIS</h2>
<pre><code>argv0 realname zero args</code></pre><h2>DESCRIPTION</h2>
<p><i>realname</i> is one argument. <i>zero</i> is one argument. <i>args</i> is any number of arguments.</p>
<p><b>argv0</b> runs the program stored as <i>realname</i> on disk, with <i>zero</i> as the 0th argument (rather than <i>realname</i>) and <i>args</i> as the remaining arguments.</p> <h2>APPLICATIONS</h2>
<p>Some programs pay special attention to the 0th argument. <b>argv0</b> makes these programs usable from shell scripts.</p>
<p>For example,</p>
<dl> 
 
<dd>argv0 /bin/csh -csh</dd>
</dl>
<p>runs /bin/csh with a 0th argument of -csh. /bin/csh will think it is a login shell and behave accordingly.</p>
<p>As another example, the command</p>
<dl> 
 
<dd>tcpserver 0 ftp argv0 tcpd ftpd -l -A</dd>
</dl>
<p>has a similar effect to the line</p>
<dl> 
 
<dd>ftp stream tcp nowait root tcpd ftpd -l -A</dd>
</dl>
<p>in /etc/inetd.conf. The tcpd program is run with 0th argument ftpd and remaining arguments -l -A. Note that tcpd can and should be replaced by the <b>-x</b> option of <b>tcpserver</b>(1):</p>
<dl> 
 
<dd>tcpserver -x ftp.tcp 0 ftp ftpd -l -A</dd>
</dl> <h2>SEE ALSO</h2>
<p>tcpserver(1), <a href="/docs/linux/man/1-tcprules/">tcprules</a>(1), tcprulescheck(1), fixcrio(1), recordio(1), rblsmtpd(1), tcpclient(1), <a href="/docs/linux/man/1-who/">who@</a>(1), <a href="/docs/linux/man/1-date/">date@</a>(1), <a href="/docs/linux/man/1-finger/">finger@</a>(1), <a href="/docs/linux/man/1-http/">http@</a>(1), tcpcat(1), mconnect(1), tcp-environ(5)</p>
<p>http://cr.yp.to/ucspi-tcp.html</p>
