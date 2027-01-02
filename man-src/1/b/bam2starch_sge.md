---
title: "bam2starch_sge(1)"
name: "bam2starch_sge"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bam2starch_sge/"
description: "bam2starch_sge – manual page for bam2starch_sge 2.4.42+dfsg"
---

<p>bam2starch_sge – manual page for bam2starch_sge 2.4.42+dfsg</p> <h2>SYNOPSIS</h2>
<pre><code>bam2starch_sge [--help] [--clean] &lt;input-indexed-bam-file&gt; [output-starch-file]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Pass in the name of an indexed BAM file to create a Starch archive using the cluster.</dd> 
 
<dd>(stdin isn't supported through this wrapper script, but Starch supports it natively.)</dd> 
 
<dd>Add <b>--clean</b> to remove &lt;input-indexed-bam-file&gt; after starching it up.</dd> 
 
<dd>You can pass in the name of the output Starch archive to be created. Otherwise, the output will have the same name as the input file, with an additional</dd>
</dl>
<dl> 
<dt>'.starch' ending.</dt> 
<dd>If the input file ends with '.bam', that will be stripped off.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bam2starch_sge</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bam2starch_sge</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bam2starch_sge</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
