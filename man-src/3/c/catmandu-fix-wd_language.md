---
title: "Catmandu::Fix::wd_language(3)"
name: "catmandu-fix-wd_language"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-wd_language/"
description: "Catmandu::Fix::wd_language – Limit string values in a Wikidata entity record to a selected language"
---

<p>Catmandu::Fix::wd_language – Limit string values in a Wikidata entity record to a selected language</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Fix modifies a Wikidata entity record, as imported by Catmandu::Importer::Wikidata, by deleting all language tagged strings (in &quot;aliases&quot;, &quot;labels&quot;, and &quot;descriptions&quot;) except a selected language. The strings are also simplified as done with Catmandu::Fix::wd_simple_strings.</p> <h2>AUTHOR</h2>
<p>Jakob Voß</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
