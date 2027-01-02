---
title: "Config::Model::models::Dpkg::Upstream::Metadata::Registry(3)"
name: "config-model-models-dpkg-upstream-metadata-registry"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-upstream-metadata-registry/"
description: "Config::Model::models::Dpkg::Upstream::Metadata::Registry – Configuration class Dpkg::Upstream::Metadata::Registry"
---

<p>Config::Model::models::Dpkg::Upstream::Metadata::Registry – Configuration class Dpkg::Upstream::Metadata::Registry</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>This field shall point to external catalogs/registries of software. The field features an array of &quot;Name (of registry) - Entry (ID of software in that catalog)&quot; pairs. The names and entries shall only be names, not complete URIs, to avoid any bias on mirrors etc.</p> <h2>Elements</h2> <h3>Name - Name (of registry)</h3>
<p>Valid Name entries for Registry are: bio.tools, biii, OMICtools, SciCrunch, conda:bioconda, opam and PyPI. Other channels of conda can be referenced analogously by their name, for instance conda:conda-forge or conda:r, but may not yet be prepared to be interpreted. Special value of Entry NA means that a catalog/registry is confirmed to not have an entry for this software. <i> Optional. Type uniline. </i></p> <h3>Entry - ID of software in that catalog</h3>
<p><i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2026, Dominique Dumont</dt> 

</dl>
