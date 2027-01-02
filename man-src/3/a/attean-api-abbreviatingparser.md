---
title: "Attean::API::AbbreviatingParser(3)"
name: "attean-api-abbreviatingparser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-abbreviatingparser/"
description: "Attean::API::AbbreviatingParser – Role for parsers that use construct absolute IRIs based on prefixed names or base IRIs"
---

<p>Attean::API::AbbreviatingParser – Role for parsers that use construct absolute IRIs based on prefixed names or base IRIs</p> <h2>VERSION</h2>
<p>This document describes Attean::API::AbbreviatingParser version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::AbbreviatingParser role defines an API for parsers of RDF and SPARQL result data that construct absolute IRIs during parsing by using IRI prefixes and base IRIs.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Parser role.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;base&quot;</dt> 
<dd>An IRI object representing the base against which relative IRIs in the parsed data are resolved (may be set explicitly or set by a directive in the input data).</dd> 
<dt>&quot;namespaces&quot;</dt> 
<dd>A HASH reference mapping prefix strings to URI::NamespaceMap objects.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
