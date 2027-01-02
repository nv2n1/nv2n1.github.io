---
title: "Analizo::Metric::ResponseForClass(3)"
name: "analizo-metric-responseforclass"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-metric-responseforclass/"
description: "Analizo::Metric::ResponseForClass – Response for Class (RFC) metric"
---

<p>Analizo::Metric::ResponseForClass – Response for Class (RFC) metric</p> <h2>DESCRIPTION</h2>
<p>The metric calculation is based on the following article and calculates the sum between the number of methods in the module and the number of functions called by each module function.</p>
<p>Article: <i>A metrics suite for object oriented design</i> by Shyam R. Chidamber and Chris F. Kemerer.</p>
<p>See the paragraph about Response for Class in the article:</p>
<p>... The response set of a class is a set of methods that can potentially be executed in response to a message received by an object of that class. The cardinality of this set is a measure of the attributes of objects in the class. Since it specifically includes methods called from outside the class, it is also a measure of the potential communication between the class and other classes.</p>
