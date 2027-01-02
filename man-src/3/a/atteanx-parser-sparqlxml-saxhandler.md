---
title: "AtteanX::Parser::SPARQLXML::SAXHandler(3)"
name: "atteanx-parser-sparqlxml-saxhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-sparqlxml-saxhandler/"
description: "AtteanX::Parser::SPARQLXML::SAXHandler – XML parser for SPARQL XML Results format"
---

<p>AtteanX::Parser::SPARQLXML::SAXHandler – XML parser for SPARQL XML Results format</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::SPARQLXML::SAXHandler version 0.035</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered unstable. In the future, this module may change in backwards-incompatible ways, or be removed entirely.</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Parser::SPARQLXML::SAXHandler;</code></pre><h2>METHODS</h2>
<dl> 
<dt>&quot;new ( [ \&amp;handler ] )&quot;</dt> 
<dd>Returns a new XML::SAX handler object. If &amp;handler is supplied, it will be called with a variable bindings object as each is parsed, bypassing the normal process of collecting the results for retrieval via an iterator object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
