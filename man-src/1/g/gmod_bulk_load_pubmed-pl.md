---
title: "gmod_bulk_load_pubmed.pl(1)"
name: "gmod_bulk_load_pubmed-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_bulk_load_pubmed-pl/"
description: "gmod_bulk_load_pubmed.pl – stores pubmed entries in the database"
---

<p>gmod_bulk_load_pubmed.pl – stores pubmed entries in the database</p> <h2>DESCRIPTION</h2>
<pre> Usage: perl gmod_bulk_load_pubmed.pl -H [dbhost] -D [dbname]  [-vt] -i file
</pre>
<p>parameters</p>
<dl> 
<dt>-H</dt> 
<dd>hostname for database</dd> 
<dt>-D</dt> 
<dd>database name</dd> 
<dt>-i</dt> 
<dd>input file [required]</dd> 
<dt>-v</dt> 
<dd>verbose output</dd> 
<dt>-t</dt> 
<dd>trial mode. Do not perform any store operations at all.</dd> 
<dt>-g</dt> 
<dd>GMOD database profile name (can provide host and DB name) Default: 'default'</dd>
</dl> <h3>If not using a GMOD database profile (option -g) then you must provide the following parameters</h3>
<dl> 
<dt>-u</dt> 
<dd>user name</dd> 
<dt>-d</dt> 
<dd>database driver name (i.e. 'Pg' for postgres)</dd> 
<dt>-p</dt> 
<dd>password for youe user to connect to the database</dd>
</dl>
<p>The script stores pubmed entries in the database. Existing ones are ignored. Input file should contain a list of pubmed ids. Then a new Publication object (Bio::Chado::Schema::Pub::Pub) with accession= PMID, the publication specs are fetched from Entrez (using eUtils) which sets the different fields in the Publication object. When the publication is stored, a new dbxref is stored first (see Chado General module)</p> <h3>This script works with Chado schema and accesse the following tables:</h3>
<dl> 
<dt>pub</dt> 
 
<dt>pubauthor</dt> 
 
<dt>pubprop</dt> 
 
<dt>dbxref</dt> 
 
<dt>pub_dbxref</dt> 

</dl> <h2>AUTHOR</h2>
<p>Naama Menda &lt;nm249@cornell.edu&gt;</p> <h2>VERSION AND DATE</h2>
<p>Version 1.1, April 2010.</p>
