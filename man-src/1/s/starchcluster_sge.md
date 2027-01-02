---
title: "starchcluster_sge(1)"
name: "starchcluster_sge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starchcluster_sge/"
description: "starchcluster_sge – manual page for starchcluster_sge 2.4.42+dfsg"
---

<p>starchcluster_sge – manual page for starchcluster_sge 2.4.42+dfsg</p> <h2>SYNOPSIS</h2>
<pre><code>starchcluster_sge [--help] [--clean] &lt;input-bed-file&gt; [output-starch-file]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Pass in the name of a BED file to create a starch archive using the cluster.</dd> 
 
<dd>(stdin isn't supported through this wrapper script, but starch supports it natively.)</dd> 
 
<dd>Add <b>--clean</b> to remove &lt;input-bed-file&gt; after starching it up.</dd> 
 
<dd>You can pass in the name of the output starch archive to be created. Otherwise, the output will have the same name as the input file, with an additional</dd>
</dl>
<dl> 
<dt>'.starch' ending.</dt> 
<dd>If the input file ends with '.bed', that will be stripped off.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>starchcluster_sge</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>starchcluster_sge</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info starchcluster_sge</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
