---
title: "Analizo::Metric::LackOfCohesionOfMethods(3)"
name: "analizo-metric-lackofcohesionofmethods"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-metric-lackofcohesionofmethods/"
description: "Analizo::Metric::LackOfCohesionOfMethods – Lack of Cohesion of Methods (LCOM4) metric"
---

<p>Analizo::Metric::LackOfCohesionOfMethods – Lack of Cohesion of Methods (LCOM4) metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the cohesion of the class.</p>
<p>Article:</p>

<pre>   M. Hitz and B. Montazeri, &quot;Measuring coupling and cohesion in
   object-oriented systems,&quot; in Proceedings of the International. Symposium on
   Applied Corporate Computing, 1995.
   http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.409.4862
</pre>
<p>The LCOM4 value for a module is the number of connected components of an undirected graph, where the nodes are the module's subroutines (methods, functions etc.), and the edges indicate that two subroutines use at least one attribute/variable in common, or that one subroutines calls the other. These connected components represent independent parts of a module, and modules that have more than one of them have independent, distinct responsibilities.</p>
<p>You can see a study using the LCOM4 metric on the following paper:</p>

<pre>   Terceiro, Antonio, et al. &quot;Understanding structural complexity evolution: A
   quantitative analysis.&quot; Software Maintenance and Reengineering (CSMR), 2012
   16th European Conference on. IEEE, 2012. NBR 6023
   http://ieeexplore.ieee.org/abstract/document/6178856/
</pre>
<p>For a comparative study on the various LCOM1, LCOM2, LCOM3, LCOM4 and LCOM5 see:</p>

<pre>   Kaur, Taranjeet, and Rupinder Kaur. &quot;Comparison of various lacks of Cohesion
   Metrics.&quot; International Journal of Computer Trends and Technology (IJCTT)
   4.5 (2013). NBR 6023
   http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.686.2543
</pre>
