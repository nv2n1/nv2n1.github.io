---
title: "Catmandu::VIAF(3)"
name: "catmandu-viaf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-viaf/"
description: "Catmandu::VIAF – Retrieve items from the VIAF authority file"
---

<p>Catmandu::VIAF – Retrieve items from the VIAF authority file</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu export VIAF --id 102333412 to YAML
    ---
    dcterms:identifier: '102333412'
    guid: http://viaf.org/viaf/102333412
    schema:birthDate: 1775-12-16
    schema:deathDate: 1817-07-18
    schema:description: English novelist
    skos:prefLabel: Jane Austen
    ...
    # From a Catmandu Fix
    lookup_in_store(authortName, VIAF, lang:'nl-NL', fallback_lang:'en-US')
    # Perform a direct match between a name and a mainHeadingEl from VIAF
    viaf_match(authorName, -lang:'nl-NL', -fallback_lang:'en-US')
    # Perform a search for a name in VIAF
    viaf_search(authorName, -lang:'nl-NL', -fallback_lang:'en-US')</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::Store::VIAF</li> <li>Catmandu::Fix::viaf_match</li> <li>Catmandu::Fix::viaf_search</li> <li>Catmandu::VIAF::API</li>
</ul> <h2>AUTHORS</h2>
<p>Matthias Vandermaesen &lt;matthias.vandermaesen@vlaamsekunstcollectie.be&gt; Pieter De Praetere &lt;pieter@packed.be&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by PACKED, vzw, Vlaamse Kunstcollectie, vzw.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, Version 3, June 2007.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::Store::VIAF Catmandu::Fix::viaf_search Catmandu::Fix::viaf_match</p>
