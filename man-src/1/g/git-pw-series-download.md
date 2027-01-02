---
title: "git-pw-series-download(1)"
name: "git-pw-series-download"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-series-download/"
description: "git-pw-series-download – Download series in mbox format."
---

<p>git-pw-series-download – Download series in mbox format.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw series download [OPTIONS] SERIES_ID [OUTPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Download series in mbox format.</p>
<p> <br/> Download a series but do not apply it. ``OUTPUT`` is optional and can be an <br/> output path or ``-`` to output to ``stdout``. If ``OUTPUT`` is not <br/> provided, the output path will be automatically chosen.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--separate</b></dt> 
<dd>Download each series patch to a separate file</dd> 
<dt><b>--combined</b></dt> 
<dd>Download all series patches to one file</dd>
</dl>
