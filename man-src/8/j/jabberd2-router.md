---
title: "jabberd2-router(8)"
name: "jabberd2-router"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jabberd2-router/"
description: "jabberd2-router – XML packet distributor"
---

<p>jabberd2-router – XML packet distributor</p> <h2>SYNOPSIS</h2>
<pre><code>jabberd2-router [-h] [-c config] [-D]</code></pre><h2>DESCRIPTION</h2>
<p><b>jabberd2-router</b> is the core component of the jabberd system. It passes XML packets between the components, and manages the entry and exit of components onto the network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>Alternate configuration file to use. The compiled-in default is /etc/jabberd2/router.xml.</dd> 
<dt><b>-D</b></dt> 
<dd>Print debugging output. You should configure jabberd with the --enable-debug switch to enable this.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jabberd/">jabberd</a></b>(8) <b>jabberd2-c2s</b>(8) <b>jabberd2-s2s</b>(8) <b>jabberd2-sm</b>(8)</p> <h2>AUTHOR</h2>
<p>Robert Norris &lt;rob@cataclysm.cx&gt;</p>
