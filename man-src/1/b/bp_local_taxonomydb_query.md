---
title: "bp_local_taxonomydb_query(1)"
name: "bp_local_taxonomydb_query"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_local_taxonomydb_query/"
description: "bp_local_taxonomydb_query – query a local TaxonomyDB for species or taxonid"
---

<p>bp_local_taxonomydb_query – query a local TaxonomyDB for species or taxonid</p> <h2>DESCRIPTION</h2>
<p>This script provides an example implementation of access to a local Taxonomy database implemented with Berkeley DB (DB_File module is needed).</p>
<p>Usage:</p>

<pre> bp_local_taxonomydb_query.PLS: [-v] --nodes nodes.dmp --names names.dmp &quot;Genus1 species1&quot; &quot;Genus2 species2&quot;
</pre>
<p>Providing the nodes.dmp and names.dmp files from the NCBI Taxonomy dump (see Bio::DB::Taxonomy::flatfile for more info) is only necessary on the first time running. This will create the local indexes and may take quite a long time. However once created, these indexes will allow fast access for species to taxon id OR taxon id to species name lookups.</p>
