---
title: "CQL::TermNode(3)"
name: "cql-termnode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-termnode/"
description: "CQL::TermNode – represents a terminal Node in a CQL Parse Tree"
---

<p>CQL::TermNode – represents a terminal Node in a CQL Parse Tree</p>  <h2>DESCRIPTION</h2>
<p>CQL::TermNode represents a terminal in a CQL parse tree. A term node consists of the string itself with optional qualifier string and relation. Examples could include:</p>
<ul> <li>george</li> <li>dc.creator=george</li>
</ul> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor which has must have at least a term attribute, and can also include optional qualifier and modifier terms.</p> <h3><b>getQualifier()</b></h3>
<p>Get the qualifier in the terminal.</p> <h3><b>getRelation()</b></h3>
<p>Get the relation in the terminal.</p> <h3><b>getTerm()</b></h3>
<p>Get the actual term string in the terminal.</p> <h3><b>toCQL()</b></h3>
<p>Returns a CQL representation of the terminal node.</p> <h3><b>toSwish()</b></h3> <h3><b>toXCQL()</b></h3> <h3><b>toLucene()</b></h3>
