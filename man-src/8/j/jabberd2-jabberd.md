---
title: "jabberd2-jabberd(8)"
name: "jabberd2-jabberd"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jabberd2-jabberd/"
description: "jabberd – jabberd startup script"
---

<p>jabberd – jabberd startup script</p> <h2>SYNOPSIS</h2>
<pre><code>jabberd [-h] [-c config] [-D]</code></pre><h2>DESCRIPTION</h2>
<p><b>jabberd</b> is a script that runs the various components that make up the jabberd &quot;server&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>Alternate configuration file to use. The compiled-in default is /etc/jabberd2/jabberd.cfg</dd> 
<dt><b>-D</b></dt> 
<dd>Print debugging output. You should configure jabberd with the --enable-debug switch to enable this.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jabberd2-c2s</b>(8) <b>jabberd2-router</b>(8) <b>jabberd2-s2s</b>(8) <b>jabberd2-sm</b>(8)</p> <h2>AUTHOR</h2>
<p>Robert Norris &lt;rob@cataclysm.cx&gt;</p>
