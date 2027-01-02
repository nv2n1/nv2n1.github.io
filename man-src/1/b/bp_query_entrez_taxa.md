---
title: "bp_query_entrez_taxa(1)"
name: "bp_query_entrez_taxa"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_query_entrez_taxa/"
description: "bp_query_entrez_taxa – query Entrez taxonomy database and print out information"
---

<p>bp_query_entrez_taxa – query Entrez taxonomy database and print out information</p> <h2>USAGE</h2>
<p>bp_query_entrez_taxa &quot;Homo sapiens&quot; &quot;Saccharomyces cerevisiae&quot; Rhizopus Metazoa bp_query_entrez_taxa -gi 28800981 -gi 54301680 -db nucleotide bp_query_entrez_taxa -gi 71836523 -db protein</p>

<pre> Provide the genus and species name in quotes, you can also query for
 a non-species node like Family or Order
</pre>
<p>Command-line options: <br/> -v or --verbose : print verbose debugging info <br/> -gi : one or many GI numbers to lookup taxon id for <br/> -db : the sequence db (nucleotide or protein) the GI is for</p>

<pre>   other arguments are assumed to be species names to lookup in taxonomy db
</pre> <h2>AUTHOR</h2>
<p>Jason Stajich jason-at-bioperl-dot-org</p>
