---
title: "Analizo::GlobalMetric::ChangeCost(3)"
name: "analizo-globalmetric-changecost"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-globalmetric-changecost/"
description: "Analizo::GlobalMetric::ChangeCost – Change Cost global metric"
---

<p>Analizo::GlobalMetric::ChangeCost – Change Cost global metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the degree to which a change to any file causes a (potential) change to other files in the system.</p>
<p>Article: Exploring the Structure of Complex Software Designs: An Empirical Study of Open Source and Proprietary Code by Alan MacCormack, John Rusnak and Carliss Baldwin.</p>
<p>See the paragraph about Change Cost in the article:</p>
<p>&quot;... characterize the structure of a design is by measuring the degree of 'coupling' it exhibits, as captured by the degree to which a change to any single element causes a (potential) change to other elements in the system, either directly or indirectly (i.e., through a chain of dependencies that exist across elements).</p>
<p>... measures the percentage of elements affected, on average, when a change is made to one element in the system.&quot;</p>
