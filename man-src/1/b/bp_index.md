---
title: "bp_index(1)"
name: "bp_index"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_index/"
description: "bp_index.pl – indexes files for use by bp_fetch.pl"
---

<p>bp_index.pl – indexes files for use by bp_fetch.pl</p> <h2>SYNOPSIS</h2>
<pre><code>bp_index.pl index_name file1 file2 etc.</code></pre><h2>DESCRIPTION</h2>
<p>bp_index.pl builds a bioperl index for the sequence files given in the argument list, under the index name. For example</p>

<pre>   bp_index.pl nrdb /data/nrdb/nrdb.fasta
</pre>
<p>would build an index called 'nrdb' as the index name for the file nrdb.fasta, and</p>

<pre>   bp_index.pl -fmt EMBL swiss /data/swiss/*.dat
</pre>
<p>would build an index called swiss for all the files in /data/swiss which end in .dat which are in EMBL format.</p>
<p>The indexes are built using the Bio/Index/* modules, in particular, Bio::Index::EMBL and the Bio::Index::Fasta modules. Any script which uses these modules can use the index. A good example script is bp_fetch which fetches sequences and pipes them to STDOUT, for example</p>

<pre>   bp_fetch swiss:ROA1_HUMAN
</pre>
<p>gets the ROA1_HUMAN sequence from the swiss index and writes it as fasta format on STDOUT.</p> <h2>OPTIONS</h2>
<pre>  -fmt  &lt;format&gt;   - Fasta (default), swiss or EMBL
  -dir  &lt;dir&gt;      - directory where the index files are found
                     (overrides BIOPERL_INDEX environment variable)
</pre>
<p>Options for expert use</p>

<pre>  -type &lt;db_type&gt;  - DBM_file type. 
                     (overrides BIOPERL_INDEX_TYPE environment variable)
  -v               - report every index addition (debugging)
</pre> <h2>ENVIRONMENT</h2>
<p>bp_index and bp_fetch coordinate where the databases lie using the environment variable BIOPERL_INDEX. This can be overridden using the -dir option. There is no default value, so you must use the -dir option or set BIOPERL_INDEX.</p>
<p>The DB type is coordinated with BIOPERL_INDEX_TYPE which if it is not there, defaults to whatever the bioperl modules have installed, which itself defaults to SDBM_File.</p> <h2>USING IT YOURSELF</h2>
<p>bp_index.pl is a script that drives the Index modules. If you want to use this script heavily in your work, if it is Perl based, it is almost certainly better to look at the code in this script and copy it across (probably you will be more likely to want to use the bp_fetch code).</p> <h2>EXTENDING IT</h2>
<p>bp_index is just a wrapper around James Gilbert's excellent Index modules found in bioperl</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt;</p>
