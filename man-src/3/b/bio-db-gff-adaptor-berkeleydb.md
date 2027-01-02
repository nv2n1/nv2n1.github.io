---
title: "Bio::DB::GFF::Adaptor::berkeleydb(3)"
name: "bio-db-gff-adaptor-berkeleydb"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-berkeleydb/"
description: "Bio::DB::GFF::Adaptor::berkeleydb – Bio::DB::GFF database adaptor for in-memory databases"
---

<p>Bio::DB::GFF::Adaptor::berkeleydb -- Bio::DB::GFF database adaptor for in-memory databases</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::GFF;
  my $db = Bio::DB::GFF-&gt;new(-adaptor=&gt; 'berkeleydb',
                             -create =&gt; 1, # on initial build you need this
                             -dsn    =&gt; '/usr/local/share/gff/dmel');
  # initialize an empty database, then load GFF and FASTA files
  $db-&gt;initialize(1);
  $db-&gt;load_gff('/home/drosophila_R3.2.gff');
  $db-&gt;load_fasta('/home/drosophila_R3.2.fa');
  # do queries
  my $segment  = $db-&gt;segment(Chromosome =&gt; '1R');
  my $subseg   = $segment-&gt;subseq(5000,6000);
  my @features = $subseg-&gt;features('gene');</code></pre><p>See Bio::DB::GFF for other methods.</p><h2>DESCRIPTION</h2>
<p>This adaptor implements a berkeleydb-indexed version of Bio::DB::GFF. It requires the DB_File and Storable modules. It can be used to store and retrieve short to medium-length GFF files of several million features in length.</p> <h2>CONSTRUCTOR</h2>
<p>Use Bio::DB::GFF-&gt;<b>new()</b> to construct new instances of this class. Three named arguments are recommended:</p>

<pre> Argument    Description
 --------    -----------
 -adaptor    Set to &quot;berkeleydb&quot; to create an instance of this class.
 -dsn        Path to directory where the database index files will be stored (alias -db)
 -autoindex  Monitor the indicated directory path for FASTA and GFF files, and update the
               indexes automatically if they change (alias -dir)
 -write      Set to a true value in order to update the database.
 -create     Set to a true value to create the database the first time
               (implies -write)
 -tmp        Location of temporary directory for storing intermediate files
               during certain queries.
 -preferred_groups  Specify the grouping tag. See L&lt;Bio::DB::GFF&gt;
</pre>
<p>The -dsn argument selects the directory in which to store the database index files. If the directory does not exist it will be created automatically, provided that the current process has sufficient privileges. If no -dsn argument is specified, a database named &quot;test&quot; will be created in your system's temporary files directory.</p>
<p>The -tmp argument specifies the temporary directory to use for storing intermediate search results. If not specified, your system's temporary files directory will be used. On Unix systems, the TMPDIR environment variable is honored. Note that some queries can require a lot of space.</p>
<p>The -autoindex argument, if present, selects a directory to be monitored for GFF and FASTA files (which can be compressed with the gzip program if desired). Whenever any file in this directory is changed, the index files will be updated. Note that the indexing can take a long time to run: anywhere from 5 to 10 minutes for a million features. An alias for this argument is -dir, which gives this adaptor a similar flavor to the &quot;memory&quot; adaptor.</p>
<p>-dsn and -dir can point to the same directory. If -dir is given but -dsn is absent the index files will be stored into the directory containing the source files. For autoindexing to work, you must specify the same -dir path each time you open the database.</p>
<p>If you do not choose autoindexing, then you will want to load the database using the bp_load_gff.pl command-line tool. For example:</p>

<pre> bp_load_gff.pl -a berkeleydb -c -d /usr/local/share/gff/dmel dna1.fa dna2.fa features.gff
</pre> <h2>METHODS</h2>
<p>See Bio::DB::GFF for inherited methods</p> <h2>BUGS</h2>
<p>The various get_Stream_* methods and the <b>features()</b> method with the -iterator argument only return an iterator after the query runs completely and the module has been able to generate a temporary results file on disk. This means that iteration is not as big a win as it is for the relational-database adaptors.</p>
<p>Like the dbi::mysqlopt adaptor, this module uses a binning scheme to speed up range-based searches. The binning scheme used here imposes a hard-coded 1 gigabase (1000 Mbase) limit on the size of the largest chromosome or other reference sequence.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bioperl</p> <h2>AUTHORS</h2>
<p>Vsevolod (Simon) Ilyushchenko &gt;simonf@cshl.edu&lt; Lincoln Stein &gt;lstein@cshl.edu&lt;</p>
<p>Copyright (c) 2005 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>_feature_by_name</h3>
<pre> Title   : _feature_by_name
 Usage   : $db-&gt;get_features_by_name($class,$name,$callback)
 Function: get a list of features by name and class
 Returns : count of number of features retrieved
 Args    : name of feature, class of feature, and a callback
 Status  : protected
</pre>
<p>This method is used internally. The callback arguments are those used by <b>make_feature()</b>.</p>
