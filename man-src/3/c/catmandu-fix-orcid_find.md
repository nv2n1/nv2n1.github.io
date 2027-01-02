---
title: "Catmandu::Fix::orcid_find(3)"
name: "catmandu-fix-orcid_find"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-orcid_find/"
description: "Catmandu::Fix::orcid_find – find an ORCID id for a query"
---

<p>Catmandu::Fix::orcid_find – find an ORCID id for a query</p> <h2>SYNOPSIS</h2>
<pre><code>   # Find ORCID bio for a query
   # query:
   #     q: "Johson"
   orcid_find(query)
   if exists(orcid.orcid-search-results.num-found)
       copy_field(orcid.orcid-search-results.orcid-search-result.0.orcid-profile.orcid-identifier.path,id)
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix, WWW::ORCID</p>
