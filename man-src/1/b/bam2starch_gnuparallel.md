---
title: "bam2starch_gnuParallel(1)"
name: "bam2starch_gnuparallel"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bam2starch_gnuparallel/"
description: "bam2starch_gnuParallel – manual page for bam2starch_gnuParallel 2.4.42+dfsg"
---

<p>bam2starch_gnuParallel – manual page for bam2starch_gnuParallel 2.4.42+dfsg</p> <h2>SYNOPSIS</h2>
<pre><code>bam2starch_gnuParallel [--help] [--clean] &lt;input-indexed-bam-file&gt; [output-starch-file]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Pass in the name of an indexed BAM file to create a Starch file using GNU Parallel.</dd> 
 
<dd>(stdin isn't supported through this wrapper script.)</dd> 
 
<dd>Add <b>--clean</b> to remove &lt;input-indexed-bam-file&gt; after starching it up.</dd> 
 
<dd>You can pass in the name of the output Starch archive to be created. Otherwise, the output will have the same name as the input file, with an additional</dd>
</dl>
<dl> 
<dt>'.bed' ending.</dt> 
<dd>If the input file ends with '.bam', that will be stripped off.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bam2starch_gnuParallel</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bam2starch_gnuParallel</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bam2starch_gnuParallel</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
