---
title: "reapr-pipeline(1)"
name: "reapr-pipeline"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-pipeline/"
description: "reapr-pipeline – run the REAPR pipeline"
---

<p>reapr-pipeline – run the REAPR pipeline</p> <h2>SYNOPSIS</h2>
<pre><code>reapr pipeline [options] &lt;assembly.fa&gt; &lt;in.bam&gt; &lt;outdirectory&gt; [perfectmapprefix]</code></pre><h2>DESCRIPTION</h2>
<p>[perfectmapprefix] is optional and should be the prefix used when task <b>perfectmap</b> was run.</p>
<p>It is assumed that reads in &lt;in.bam&gt; are 'innies', i.e. the correct orientation is reads in a pair pointing towards each other (--→ ←--).</p> <h2>OPTIONS</h2>
<p><b>-stats|fcdrate|score|break option=value</b></p>
<p>You can pass options to <b>stats</b>, <b>fcdrate</b>, <b>score</b> or <b>break</b> if you want to change the default settings. These can be used multiple times to use more than one option. e.g.: <b>-stats i=100 -stats j=1000</b> If an option has no value, use <b>1</b>. e.g. <b>-break b=1</b></p>
<p><b>-fcdcut</b> &lt;float&gt;</p>
<p>Set the fcdcutoff used when running score. Default is to run fcdrate to determine the cutoff. Using this option will skip fcdrate and use the given value.</p>
<p><b>-x</b></p>
<p>By default, a bash script is written to run all the pipeline stages. Using this option stops the script from being run.</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
