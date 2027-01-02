---
title: "RDF::Query::Federate::Plan(3)"
name: "rdf-query-federate-plan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-federate-plan/"
description: "RDF::Query::Federate::Plan – Executable query plan nodes."
---

<p>RDF::Query::Federate::Plan – Executable query plan nodes.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Federate::Plan version 2.919.</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered deprecated. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;generate_plans ( $algebra, $execution_context, %args )&quot;</dt> 
<dd>Returns a list of equivalent query plan objects for the given algebra object.</dd> 
<dt>&quot;label_plan_with_services ( $plan, $context )&quot;</dt> 
<dd>Labels the supplied plan object with the URIs of applicable services that are capable of answering the query represented by the plan.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2009 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
