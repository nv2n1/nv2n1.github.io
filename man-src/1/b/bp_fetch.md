---
title: "bp_fetch(1)"
name: "bp_fetch"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_fetch/"
description: "bp_fetch.pl – fetches sequences from bioperl indexed databases"
---

<p>bp_fetch.pl – fetches sequences from bioperl indexed databases</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_fetch.pl swiss:ROA1_HUMAN
  bp_fetch.pl net::genbank:JX295726
  bp_fetch.pl net::genpept:ROA1_HUMAN
  bp_fetch.pl ace::myserver.somewhere.edu,21000:X56676
  bp_fetch.pl -fmt GCG swiss:ROA1_HUMAN</code></pre><h2>DESCRIPTION</h2>
<p>Fetches sequences using the DB access systems in Bioperl. The most common use of this is to bp_fetch sequences from bioperl indices built using bpindex.pl, or to fetch sequences from the NCBI website</p>
<p>The format for retrieving sequences is delibrately like the GCG/EMBOSS format like the following:</p>

<pre>  db:name
</pre>
<p>with the potential of putting in a 'meta' database type, being</p>

<pre>  meta::db:name
</pre>
<p>The meta information can be one of three types</p>

<pre>  local - local indexed flat file database
  net   - networked http: based database
  ace   - ACeDB database
</pre>
<p>This information defaults to 'local' for database names with no meta db information</p> <h2>OPTIONS</h2>
<pre>  -fmt  &lt;format&gt; - Output format
                   Fasta (default), EMBL, Raw, swiss or GCG
  -acc           - string is an accession number, not an
                   id.
</pre>
<p>options only for expert use</p>

<pre>  -dir  &lt;dir&gt;    - directory to find the index files
                  (overrides BIOPERL_INDEX environment variable)
  -type &lt;type&gt;   - type of DBM file to open
                  (overrides BIOPERL_INDEX_TYPE environment variable)
</pre> <h2>ENVIRONMENT</h2>
<p>bp_index and bp_fetch coordinate where the databases lie using the environment variable BIOPERL_INDEX. This can be overridden using the -dir option. The index type (SDBM or DB_File or another index file) is controlled by the BIOPERL_INDEX_TYPE variable. This defaults to SDBM_File</p> <h2>USING IT YOURSELF</h2>
<p>bp_fetch is a wrapper around the bioperl modules which support the Bio::DB::BioSeqI abstract interface. These include:</p>

<pre>  Author          Code
  James Gilbert - Fasta indexer, Abstract indexer
  Aaron Mackay  - GenBank and GenPept DB access
  Ewan Birney   - EMBL .dat indexer
  Many people   - SeqIO code
</pre>
<p>These modules can be used directly, which is far better than using this script as a system call or a pipe to read from. Read the source code for bp_fetch to see how it is used.</p> <h2>EXTENDING IT</h2>
<p>bp_fetch uses a number of different modules to provide access to databases. Any module which subscribes to the Bio::DB::BioSeqI interface can be used here. For flat file indexers, this is best done by extending Bio::Index::Abstract, as is done in Bio::Index::EMBL and Bio::Index::Fasta. For access to other databases you will need to roll your own interface.</p>
<p>For new output formats, you need to add a new SeqIO module. The easiest thing is to look at Bio::SeqIO::Fasta and figure out how to hack it for your own format (call it something different obviously).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt;</p>
