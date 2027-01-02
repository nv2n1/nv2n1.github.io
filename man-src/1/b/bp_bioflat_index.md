---
title: "bp_bioflat_index(1)"
name: "bp_bioflat_index"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_bioflat_index/"
description: "bp_bioflat_index.pl – index sequence files using Bio::DB::Flat"
---

<p>bp_bioflat_index.pl – index sequence files using Bio::DB::Flat</p> <h2>DESCRIPTION</h2>
<pre> Create or update a biological sequence database indexed with the
 Bio::DB::Flat indexing scheme.  The arguments are a list of flat files
 containing the sequence information to be indexed.
</pre> <h2>USAGE</h2>
<pre> bp_bioflat_index.pl &lt;options&gt; file1 file2 file3...
 Options:
     --create              Create or reinitialize the index.  If not specified,
                           the index must already exist.
     --format   &lt;format&gt;   The format of the sequence files.  Must be one
                           of &quot;genbank&quot;, &quot;swissprot&quot;, &quot;embl&quot; or &quot;fasta&quot;.
     --location &lt;path&gt;     Path to the directory in which the index files
                           are stored.
     --dbname &lt;name&gt;       The symbolic name of the database to be created.
     --indextype &lt;type&gt;    Type of index to create.  Either &quot;bdb&quot; or &quot;flat&quot;.
                           &quot;binarysearch&quot; is the same as &quot;flat&quot;.
</pre>
<p>Options can be abbreviated. For example, use -i for --indextype.</p>
<p>The following environment variables will be used as defaults if the corresponding options are not provided:</p>

<pre>     OBDA_FORMAT      format of sequence file
     OBDA_LOCATION    path to directory in which index files are stored
     OBDA_DBNAME      name of database
     OBDA_INDEX       type of index to create
</pre>
