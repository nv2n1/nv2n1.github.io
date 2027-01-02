---
title: "names2kog.pl(1)"
name: "names2kog-pl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-names2kog-pl/"
description: "names2kog.pl – builds a kog-set based only on gene \"names\""
---

<p>names2kog.pl – builds a kog-set based only on gene &quot;names&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>names2kog.pl [options] &lt;input1&gt; [input2 ... ] [output file]</code></pre><h2>OPTIONS</h2>
<p>If &quot;output file&quot; exists, it is considered an input file.</p>
<p>Note: you can redefine what is considered a &quot;name&quot; from the .overrides file (like say, to &quot;product&quot; or something).</p>

<pre> Other options:
--kog &lt;seq_number&gt;=&lt;species&gt; =&gt; for manually specifying 3 letter cog species
-o&lt;filename&gt;                 =&gt;specify the output file.
</pre>
