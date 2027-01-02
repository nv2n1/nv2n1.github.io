---
title: "bp_seqfeature_load(1)"
name: "bp_seqfeature_load"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seqfeature_load/"
description: "bp_seqfeature_load.pl – Load GFF into a SeqFeature database"
---

<p>bp_seqfeature_load.pl – Load GFF into a SeqFeature database</p> <h2>DESCRIPTION</h2>
<p>Pass any number of GFF or fasta format files (or GFF with embedded fasta) to load the features and sequences into a SeqFeature database. The database (and adaptor) to use is specified on the command line. Use the --create flag to create a new SeqFeature database.</p> <h2>SYNOPSIS</h2>
<pre><code> bp_seqfeature_load.pl [options] gff_or_fasta_file1 [gff_or_fasta_file2 [...]]</code></pre><p>Try 'bp_seqfeature_load.pl --help' or '--man' for more information.</p><h2>OPTIONS</h2>
<dl> 
<dt>-d, --dsn</dt> 
<dd>DBI data source (default dbi:mysql:test)</dd> 
<dt>-n, --namespace</dt> 
<dd>The table prefix to use (default undef) Allows several independent sequence feature databases to be stored in a single database</dd> 
<dt>-s, --seqfeature</dt> 
<dd>The type of SeqFeature to create... RTSC (default Bio::DB::SeqFeature)</dd> 
<dt>-a, --adaptor</dt> 
<dd>The storage adaptor (class) to use (default DBI::mysql)</dd> 
<dt>-v, --verbose</dt> 
<dd>Turn on verbose progress reporting (default true) Use --noverbose to switch this off.</dd> 
<dt>-f, --fast</dt> 
<dd>Activate fast loading. (default 0) Only available for some adaptors.</dd> 
<dt>-T, --temporary-directory</dt> 
<dd>Specify temporary directory for fast loading (default File::Spec-&gt;<b>tmpdir()</b>)</dd> 
<dt>-i, --ignore-seqregion</dt> 
<dd>If true, then ignore ##sequence-region directives in the GFF3 file (default, create a feature for each region)</dd> 
<dt>-c, --create</dt> 
<dd>Create the database and reinitialize it (default false) Note, this will erase previous database contents, if any.</dd> 
<dt>-u, --user</dt> 
<dd>User to connect to database as</dd> 
<dt>-p, --password</dt> 
<dd>Password to use to connect to database</dd> 
<dt>-z, --zip</dt> 
<dd>Compress database tables to save space (default false)</dd> 
<dt>-S, --subfeatures</dt> 
<dd>Turn on indexing of subfeatures (default true) Use --nosubfeatures to switch this off.</dd> 
<dt>--fts</dt> 
<dd>Index the attribute table for full-text search (default false). Applicable only when --create is specified. Currently applicable to the DBI::SQLite storage adaptor only (using the most recent supported FTS indexing method, which may not be portable to older DBI::SQLite versions).</dd> 
<dt>--summary</dt> 
<dd>Generate summary statistics for coverage graphs (default false) This can be run on a previously loaded database or during the load. It will default to true if --create is used.</dd> 
<dt>-N, --nosummary</dt> 
<dd>Do not generate summary statistics to save some space and load time (default if --create is not specified, use this option to explicitly turn off summary statistics when --create is specified)</dd> 
<dt>--noalias-target</dt> 
<dd>Don't create an Alias attribute whose value is the target_id in a Target attribute (if the feature contains a Target attribute, the default is to create an Alias attribute whose value is the target_id in the Target attribute)</dd>
</dl>
<p>Please see http://www.sequenceontology.org/gff3.shtml for information about the GFF3 format. BioPerl extends the format slightly by adding a ##index-subfeatures directive. Set this to a true value if you wish the database to be able to retrieve a feature's individual parts (such as the exons of a transcript) independently of the top level feature:</p>

<pre>  ##index-subfeatures 1
</pre>
<p>It is also possible to control the indexing of subfeatures on a case-by-case basis by adding &quot;index=1&quot; or &quot;index=0&quot; to the feature's attribute list. This should only be used for subfeatures.</p>
<p>Subfeature indexing is true by default. Set to false (0) to save lots of database space and speed performance. You may use --nosubfeatures to force this.</p>
