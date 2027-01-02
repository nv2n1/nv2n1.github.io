---
title: "gmod_make_gff_from_dbxref.pl(1)"
name: "gmod_make_gff_from_dbxref-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_make_gff_from_dbxref-pl/"
description: "gmod_make_gff_from_dbxref.pl – a tool for creating a gff3 file given a list of dbxrefs and fasta files."
---

<p>gmod_make_gff_from_dbxref.pl – a tool for creating a gff3 file given a list of dbxrefs and fasta files.</p> <h2>SYNOPSYS</h2>
<pre> % gmod_make_gff_from_dbxref.pl --fasta_dir &lt;directory&gt; --tmp_dir &lt;directory&gt; \
                                &lt;dbxref_list
</pre> <h2>COMMAND-LINE OPTIONS</h2>
<pre>  --fasta_dir          Directory containing fasta files (required)
  --tmp_dir            Temporary directory (default: /tmp)
  --type               SO term to use for created features (default: region)
  --source             Column 2 of the GFF file (default: .)
</pre> <h2>DESCRIPTION</h2>
<p>This tool takes a list of tab separated db identifiers and accessions on the command line (like gmod_extract_dbxref_from_gff.pl would produce) along with a directory containing fasta files and creates a GFF file. The script tries several options for identifying the accession in the fasta description line. These are the types of things it currently tries:</p>
<dl> 
<dt>&gt;mi|5419616|mn|TC130707|</dt> 
<dd>to get TC130707</dd> 
<dt>&gt;gi|34072055|gb|CG180994.1|CG180994</dt> 
<dd>to get CG180994.1</dd> 
<dt>&gt;mi|12821100|mn|2_11498(1330441)|</dt> 
<dd>to get 2_11498.</dd> 
<dt>&gt;123456</dt> 
<dd>to get 123456 (ie, the entire line, which is the last resort).</dd>
</dl>
<p>If you have a description line that is different from this and would like help modifying this script to work with your data, please email the schema mailing list: gmod-schema@lists.sourceforge.net. If you modify the script yourself to work with your data, please also mail the schema mailing list to report your changes so they can be included.</p> <h2>AUTHOR</h2>
<p>Scott Cain &lt;cain@cshl.edu&gt;.</p>
<p>Copyright (c) 2007,2008</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
