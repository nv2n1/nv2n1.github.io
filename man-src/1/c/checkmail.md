---
title: "checkmail(1)"
name: "checkmail"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkmail/"
description: "checkmail – plays a sound file when the user receives mail"
---

<p>checkmail – plays a sound file when the user receives mail</p> <h2>SYNOPSIS</h2>
<pre><code>checkmail</code></pre><h2>DESCRIPTION</h2>
<p>The <i>checkmail</i> program checks the status of the user's mail drop. If new mail is waiting, <i>checkmail</i> runs <i>playbucket</i> to play a sound and returns an exit status of 0. If mail has been cleared, an exit status of 2 is returned. If there has been no change, an exit status of 1 is returned.</p>
<p>The <i>checkmail</i> program is intended to be used with the <b>checkCommand</b> resource of <i>xbiff</i>. To set this resource, add the following line to your <i>.Xdefaults</i> file:</p>

<p>xbiff*checkCommand: checkmail</p> <h2>FILES</h2>
<dl> 
<dt>/usr/spool/mail/$USER</dt> 
<dd>the user's mail drop</dd> 
<dt>$HOME/.mailstat</dt> 
<dd>holds the previous mail drop size</dd> 
<dt>$HOME/.mailsound</dt> 
<dd>audio file to play when there's new mail</dd>
</dl> <h2>SEE ALSO</h2>
<p>playbucket(1), <a href="/docs/linux/man/1-xbiff/">xbiff</a>(1), nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
