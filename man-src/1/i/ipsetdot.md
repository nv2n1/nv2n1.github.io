---
title: "ipsetdot(1)"
name: "ipsetdot"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipsetdot/"
description: "ipsetdot – utility of libcorkipset library"
---

<p>ipsetdot – utility of libcorkipset library</p> <h2>SYNOPSIS</h2>
<pre><code>ipsetdot [options] &lt;input filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Creates a GraphViz file showing the BDD structure of an IP set.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd>&lt;input filename&gt;</dd>
</dl>
<dl> 
<dt>The binary set file to read.</dt> 
<dd>To read from stdin, use &quot;-&quot; as the</dd>
<dd>filename.</dd></dl>
<p><b>--output=</b>&lt;filename&gt;, <b>-o</b> &lt;filename&gt;</p>
<dl> 
 
<dd>Writes the GraphViz representation of the binary IP set file to &lt;filename&gt;. If this option isn't given, then the contents will be written to standard output.</dd>
</dl>
<p><b>--verbose</b>, <b>-v</b></p>
<dl> 
<dt>Show progress information about the files being read and written.</dt> 
<dd>If</dd>
<dd>this option is not given, the only output will be any error messages that occur.</dd></dl>
<p><b>--help</b></p>
<dl> 
 
<dd>Display this help and exit.</dd>
</dl> <h3>Output format:</h3>
<dl> 
 
<dd>Internally, IP sets are represented by a binary-decision diagram (BDD). The ipsetdot program can be used to produce a GraphViz file that describes the internal BDD structure for an IP set. The GraphViz representation can then be passed in to GraphViz's &quot;dot&quot; program, for instance, to generate an image of the BDD's graph structure.</dd>
</dl>
