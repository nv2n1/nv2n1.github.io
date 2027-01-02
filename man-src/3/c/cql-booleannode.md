---
title: "CQL::BooleanNode(3)"
name: "cql-booleannode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-booleannode/"
description: "CQL::BooleanNode – represents a boolean node in a CQL parse tree"
---

<p>CQL::BooleanNode – represents a boolean node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    n/a</code></pre><h2>DESCRIPTION</h2>
<p>Base class for boolean nodes in a CQL parse tree. See CQL::AndNode and CQL::OrNode. CQL::BooleanNode inherits from CQL::Node. Typically you'll want to use CQL::AndNode or CQL::OrNode to instantiate the object.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>You must pass in both a left and right parameter, which should be CQL::Node objects.</p> <h3><b>left()</b></h3> <h3><b>right()</b></h3> <h3><b>toCQL()</b></h3> <h3><b>toSwish()</b></h3> <h3><b>toXCQL()</b></h3> <h3><b>toLucene()</b></h3>
