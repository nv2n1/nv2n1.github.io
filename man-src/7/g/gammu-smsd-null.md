---
title: "gammu-smsd-null(7)"
name: "gammu-smsd-null"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gammu-smsd-null/"
description: "gammu-smsd-null – gammu-smsd(1) backend not storing messages"
---

<p>gammu-smsd-null – <a href="/docs/linux/man/1-gammu-smsd/">gammu-smsd</a>(1) backend not storing messages</p> <h2>DESCRIPTION</h2>
<p>NULL backend does not store data at all. It could be useful in case you don't want to store messages at all and you want to process then in <b>RunOnReceive</b> handler.</p> <h2>CONFIGURATION</h2>
<p>The configuration file then can look like:</p> 
<pre>[smsd]
Service = null
RunOnReceive = /usr/local/bin/process-sms
</pre>
<p><b>See also:</b></p> <p>SMSD Configuration File</p><h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
