---
title: "bp_download_query_genbank(1)"
name: "bp_download_query_genbank"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_download_query_genbank/"
description: "bp_download_query_genbank – script to query Genbank and retrieve records"
---

<p>bp_download_query_genbank – script to query Genbank and retrieve records</p> <h2>USAGE</h2>
<pre> bp_download_query_genbank --query &quot;Neurospora[ORGN]&quot; --db nucest -o Ncrassa_ESTs.fa --format fasta
 bp_download_query_genbank --queryfile 'filewithquery' --db nucest -o Ncrassa_ESTs.fa --format fasta
</pre> <h3>Other options</h3>
<pre> Provide ONE of:
  -q --query query string OR
  --queryfile profile file with query OR
  --gi --gis --gifile file with list of GIs to download
 Database type:
 -d --db database (nucleotide [default], nucest, protein, )
 -o --out --outfile output file (results are displayed on screen otherwise)
 -f --format sequence file output format (fasta by default)
 -v --verbose debugging output
</pre> <h3>Query options</h3>
<pre> --maxids maximum number of IDs to retrieve in a set (100 at a time by default)
 --reldate 
 --maxdate maxdate for a record
 --mindate minimum date for record
 --datetype edat or mdat (entered or modified)
</pre> <h2>AUTHOR Jason Stajich</h2>
<p>Jason Stajich, jason-AT-bioperl.org</p>
