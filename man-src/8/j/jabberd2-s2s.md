---
title: "jabberd2-s2s(8)"
name: "jabberd2-s2s"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jabberd2-s2s/"
description: "jabberd2-s2s – server-to-server connector"
---

<p>jabberd2-s2s – server-to-server connector</p> <h2>SYNOPSIS</h2>
<pre><code>jabberd2-s2s [-h] [-c config] [-D]</code></pre><h2>DESCRIPTION</h2>
<p><b>jabberd2-s2s</b> manages connections between local components and other Jabber servers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>Alternate configuration file to use. The compiled-in default is /etc/jabberd2/s2s.xml.</dd> 
<dt><b>-D</b></dt> 
<dd>Print debugging output. You should configure jabberd with the --enable-debug switch to enable this.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jabberd/">jabberd</a></b>(8) <b>jabberd2-c2s</b>(8) <b>jabberd2-router</b>(8) <b>jabberd2-sm</b>(8)</p> <h2>AUTHOR</h2>
<p>Robert Norris &lt;rob@cataclysm.cx&gt;</p>
