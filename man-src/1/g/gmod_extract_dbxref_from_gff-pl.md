---
title: "gmod_extract_dbxref_from_gff.pl(1)"
name: "gmod_extract_dbxref_from_gff-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_extract_dbxref_from_gff-pl/"
description: "gmod_extract_dbxref_from_gff.pl – Extracts Dbxrefs from GFF3 lines that have Target attributes"
---

<p>gmod_extract_dbxref_from_gff.pl – Extracts Dbxrefs from GFF3 lines that have Target attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  % gmod_extract_dbxref_from_gff.pl gff_file_name &gt; output_file</code></pre><h2>DESCRIPTION</h2>
<p>For GFF3 lines of the form:</p>

<pre> chr1 CDNA  cDNA_match  69388   69593  0  -  .  Dbxref=Sorghum_CDNA:Contig_448;Target=Contig_448 75 295 +
</pre>
<p>that is, that have both Target and Dbxref attributes, this script extracts the Dbxref value and prints out a list of the database and accession parts of the Dbxref value. This functionality depends on a standard format for the Dbxref value, one where the name of the database preceeds the accession and are separated by a colon.</p> <h3>Rationale</h3>
<p>Another script, gmod_make_gff_from_dbxref.pl, takes a list of databases and accessions (like this script provides) and a directory of FASTA files and builds a GFF3 file that corresponds to those targets. The use for these files is to load them into Chado before that compuational analysis results are loaded to ensure that the database has a complete picture of the analysis performed.</p> <h2>COMMAND-LINE OPTIONS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Scott Cain &lt;cain@cshl.org&gt;</p>
<p>Copyright (c) 2007</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
