---
title: "jitterplot(1)"
name: "jitterplot"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jitterplot/"
description: "jitterplot – plot collected samples by jitterdebugger"
---

<p>jitterplot – plot collected samples by jitterdebugger</p> <h2>SYNOPSIS</h2>
<pre><code>jitterplot [OPTIONS] {hist,samples}</code></pre><h2>DESCRIPTION</h2>
<p><b>jittersamples</b> procudes plots from the collected samples by jitterdebugger.</p>
<p>hist produces a histogram plot using the default output (JSON encoded) from jitterdebugger.</p>
<p>samples procudes a plot using the all the collected samples by jitterdebugger in CSV format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help text and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show jitterplot version.</dd>
</dl> <h2>EXAMPLES</h2>
<pre># jitterdebugger -f results.json
^C
# jitterplot hist results.json
# jitterdebugger -o samples.raw
^C
# jittersamples samples.raw &gt; samples.txt
# jitterplot samples samples.txt
</pre> <h2>SEE ALSO</h2>
<p><b>jitterdebugger</b>(1) <b>jittersamples</b>(1)</p>
