---
title: "CQL::Node(3)"
name: "cql-node"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-node/"
description: "CQL::Node – base class for nodes in a CQL parse tree"
---

<p>CQL::Node – base class for nodes in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    n/a</code></pre><h2>DESCRIPTION</h2>
<p>All the CQL node classes inherit from CQL::Node. CQL::Node essentially guarantees that its children implements some methods.</p> <h3><b>toCQL()</b></h3> <h3><b>toXCQL()</b></h3> <h3><b>toSwish()</b></h3> <h3><b>toLucene()</b></h3> <h3><b>clone()</b></h3>
<p>Creates a copy of a node, and it's children. Useful if you want to modify the tree but keep a copy of the original.</p>
