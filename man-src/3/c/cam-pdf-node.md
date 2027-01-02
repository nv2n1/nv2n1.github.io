---
title: "CAM::PDF::Node(3)"
name: "cam-pdf-node"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-node/"
description: "CAM::PDF::Node – PDF element"
---

<p>CAM::PDF::Node – PDF element</p> <h2>SYNOPSIS</h2>
<pre><code>   my $node = CAM::PDF::Node-&gt;new('number', 1.0);</code></pre><h2>DESCRIPTION</h2>
<p>This is a simplistic internal class for representing arbitrary PDF data structures.</p> <h2>LICENSE</h2>
<p>Same as CAM::PDF</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;new($type, $value)</dt> 
 
<dt>$pkg-&gt;new($type, $value, $objnum)</dt> 
 
<dt>$pkg-&gt;new($type, $value, $objnum, $gennum)</dt> 
<dd>Create a new PDF element.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
