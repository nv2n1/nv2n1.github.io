---
title: "Bio::DB::GFF::Adaptor::biofetch_oracle(3)"
name: "bio-db-gff-adaptor-biofetch_oracle"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-biofetch_oracle/"
description: "Bio::DB::GFF::Adaptor::biofetch_oracle – Cache BioFetch objects in a Bio::DB::GFF database"
---

<p>Bio::DB::GFF::Adaptor::biofetch_oracle -- Cache BioFetch objects in a Bio::DB::GFF database</p> <h2>SYNOPSIS</h2>
<p>Proof of principle. Not for production use.</p><h2>DESCRIPTION</h2>
<p>This adaptor is a proof-of-principle. It is used to fetch BioFetch sequences into a Bio::DB::GFF database (currently uses a hard-coded EMBL database) as needed. This allows the Generic Genome Browser to be used as a Genbank/EMBL browser.</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright 2002 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $db = Bio::DB::GFF-&gt;new(-adaptor=&gt;'biofetch_oracle', -preferred_tags =&gt; \%preferred, @args)
 Function: create a new adaptor
 Returns : a Bio::DB::GFF object
 Args    :   -adaptor : required.  Which adaptor to use; biofetch for mysql, biofetch_oracle for Oracle
             -preferred_tags : optional.  A hash of {classname =&gt; weight,...}
                               used to determine the class and name of the feature
                               when a choice of possible feature classes is available
                               (e.g. a feature has both a 'gene' and a 'locus' tag).
                               Common defaults are provided that work well for eukaryotic
                               features (but not well for viral/prokaryotic)
              see below for additional arguments.                             
 Status  : Public
</pre>
<p>This is the constructor for the adaptor. It is called automatically by Bio::DB::GFF-&gt;new. In addition to arguments that are common among all adaptors, the following class-specific arguments are recgonized:</p>

<pre>  Argument       Description
  --------       -----------
  -dsn           the DBI data source, e.g. 'dbi:mysql:ens0040'
  -user          username for authentication
  -pass          the password for authentication
  -proxy         [['http','ftp'],'http://proxy:8080']
  -create        initialize the database
</pre>
<p>-dsn,-user and -pass indicate the local database to cache results in, and as are per Bio::DB::GFF::Adaptor::dbi. The -proxy argument allows you to set the biofetch web proxy, and uses the same syntax described for the <b>proxy()</b> method of Bio::DB::WebDBSeqI, except that the argument must be passed as an array reference.</p>
