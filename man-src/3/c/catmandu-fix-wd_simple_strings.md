---
title: "Catmandu::Fix::wd_simple_strings(3)"
name: "catmandu-fix-wd_simple_strings"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-wd_simple_strings/"
description: "Catmandu::Fix::wd_simple_strings – Simplify labels, descriptions, and aliases of Wikidata entity records"
---

<p>Catmandu::Fix::wd_simple_strings – Simplify labels, descriptions, and aliases of Wikidata entity records</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Fix modifies a Wikidata entity record by simplifying the labels, aliases, and descriptions. In particular it converts</p>

<pre>    &quot;en&quot;: { &quot;language: &quot;en&quot;, &quot;value&quot;: &quot;foo&quot; }
    &quot;en&quot;: [ { &quot;language: &quot;en&quot;, &quot;value&quot;: &quot;foo&quot; }, 
            { &quot;language: &quot;en&quot;, &quot;value&quot;: &quot;bar&quot; } ]
</pre>
<p>to</p>

<pre>    &quot;en&quot;: &quot;foo&quot;
    &quot;en&quot;: [&quot;foo&quot;,&quot;bar&quot;]
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::wd_simple applies both Catmandu::Fix::wd_simple_strings and Catmandu::Fix::wd_simple_claims.</p> <h2>AUTHOR</h2>
<p>Jakob Voß</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
