---
title: "Analizo::Metric::DepthOfInheritanceTree(3)"
name: "analizo-metric-depthofinheritancetree"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-metric-depthofinheritancetree/"
description: "Analizo::Metric::DepthOfInheritanceTree – Depth of Inheritance Tree (DIT) metric"
---

<p>Analizo::Metric::DepthOfInheritanceTree – Depth of Inheritance Tree (DIT) metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the longest path from a module to the class hierarchy root.</p>
<p>Article: <i>An empirical study of aspect-oriented metrics</i> by Eduardo Kessler Piveta, Ana Moreira, Marcelo Soares Pimenta, Joao Araujo, Pedro Guerreiro and R. Tom Price.</p>
<p>See the adaptation of the paragraph about Depth of Inheritance Tree in the article:</p>
<p>Considering a function &quot;s(x) : Module -&gt; Module&quot; that computes the super-class or super-aspect of a giver module, the value of DIT is given by:</p>

<pre>  DIT(m) = DIT(s(m)) + 1, ifc m != rootClass
  DIT(m) = 0, otherwise.
</pre>
