---
title: "RDF::Query::BGPOptimizer(3)"
name: "rdf-query-bgpoptimizer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-bgpoptimizer/"
description: "RDF::Query::BGPOptimizer – Optimizer for ordering the joins of triple patterns in a BGP"
---

<p>RDF::Query::BGPOptimizer – Optimizer for ordering the joins of triple patterns in a BGP</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::BGPOptimizer version 2.919.</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered unstable. In the future, this module may change in backwards-incompatible ways, or be removed entirely. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;ordered_triples ( $context, @triples )&quot;</dt> 
<dd>Returns a list of triples, ordered so as to optimize a left-deep join plan based on the frequency counts provided by the underlying model.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
