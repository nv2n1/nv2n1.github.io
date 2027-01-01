---
title: "probe(1)"
name: "probe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-probe/"
description: "probe – Probe a mirror site monitored by mirmon"
---

<p>probe - Probe a mirror site monitored by mirmon</p> <h2>SYNOPSIS</h2>
<pre><code>mirmon [options] &lt;url&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>probe</b> is a CLI tool of mirmon to probe a mirror site using wget or rsync. The URL can be any valid URL accepted by wget or rsync.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-d</b></dt> 
<dd>Show debug info.</dd> 
<dt><b>-t</b></dt> 
<dd>Timeout in seconds (default: 300)</dd>
</dl> <h2>EXAMPLES</h2>
<p>probe <b>-v</b> rsync://example.com/module/file</p>
<p>probe <b>-t</b> 60 https://example.com/file</p>
<p>probe <b>-q</b> http://example.com/file</p>
<p>probe <b>-d</b> ftp://example.com/file</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs to the Debian BTS, i.e. using <b>reportbug</b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright 2026 Luke Yasuda &lt;jing@jing.rocks&gt;.</p>
<p>This manpage was written by Luke Yasuda, licensed under the terms of MIT (Expat). There is absolutely no warranty.</p>
