---
title: "Analizo::Metric::AverageCycloComplexity(3)"
name: "analizo-metric-averagecyclocomplexity"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-metric-averagecyclocomplexity/"
description: "Analizo::Metric::AverageCycloComplexity – Average Cyclomatic Complexity per Method (ACCM) metric"
---

<p>Analizo::Metric::AverageCycloComplexity – Average Cyclomatic Complexity per Method (ACCM) metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the cyclomatic complexity of the program.</p>
<p>Article: <i>McCabe, Thomas J. &quot;A complexity measure.&quot; IEEE Transactions on software Engineering 4 (1976): 308-320</i>.</p>
<p>The Average Cyclomatic Complexity per Method is calculated counting the predicates (i.e., decision points, or conditional paths) on each method plus one, then a mean of all methods is returned as the final value of ACCM.</p>
<p>The cyclomatic complexity of a program represented as a graph can be calculated using a formula of graph theory:</p>

<pre>  v(G) = e - n + 2
</pre>
<p>Where &quot;e&quot; is the number of edges and &quot;n&quot; is the number of nodes of the graph.</p>
<p>Another good reference is: <i>Woodward, Martin R., Michael A. Hennell, and David Hedley. &quot;A measure of control flow complexity in program text.&quot; IEEE Transactions on Software Engineering 1 (1979): 45-50</i>.</p>
