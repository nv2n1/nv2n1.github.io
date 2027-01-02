---
title: "Bio::DB::SeqFeature::Store::berkeleydb(3)"
name: "bio-db-seqfeature-store-berkeleydb"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-berkeleydb/"
description: "Bio::DB::SeqFeature::Store::berkeleydb – Storage and retrieval of sequence annotation data in Berkeleydb files"
---

<p>Bio::DB::SeqFeature::Store::berkeleydb -- Storage and retrieval of sequence annotation data in Berkeleydb files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::SeqFeature::Store;
  # Create a database from the feature files located in /home/fly4.3 and store
  # the database index in the same directory:
  my $db = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                            -dir     =&gt; '/home/fly4.3');
  # Create a database that will monitor the files in /home/fly4.3, but store
  # the indexes in /var/databases/fly4.3
  $db    = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                            -dir     =&gt; '/home/fly4.3',
                                            -dsn     =&gt; '/var/databases/fly4.3');
  # Create a feature database from scratch
  $db    = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                            -dsn     =&gt; '/var/databases/fly4.3',
                                            -create  =&gt; 1);
  # get a feature from somewhere
  my $feature = Bio::SeqFeature::Generic-&gt;new(...);
  # store it
  $db-&gt;store($feature) or die "Couldn't store!";
  # primary ID of the feature is changed to indicate its primary ID
  # in the database...
  my $id = $feature-&gt;primary_id;
  # get the feature back out
  my $f  = $db-&gt;fetch($id);
  # change the feature and update it
  $f-&gt;start(100);
  $db-&gt;update($f) or $self-&gt;throw("Couldn't update!");
  # use the GFF3 loader to do a bulk write:
  my $loader = Bio::DB::SeqFeature::Store::GFF3Loader-&gt;new(-store   =&gt; $db,
                                                           -verbose =&gt; 0,
                                                           -fast    =&gt; 1);
  $loader-&gt;load('/home/fly4.3/dmel-all.gff');
  # searching...
  # ...by id
  my @features = $db-&gt;fetch_many(@list_of_ids);
  # ...by name
  @features = $db-&gt;get_features_by_name('ZK909');
  # ...by alias
  @features = $db-&gt;get_features_by_alias('sma-3');
  # ...by type
  @features = $db-&gt;get_features_by_type('gene');
  # ...by location
  @features = $db-&gt;get_features_by_location(-seq_id=&gt;'Chr1',-start=&gt;4000,-end=&gt;600000);
  # ...by attribute
  @features = $db-&gt;get_features_by_attribute({description =&gt; 'protein kinase'})
  # ...by the GFF "Note" field
  @result_list = $db-&gt;search_notes('kinase');
  # ...by arbitrary combinations of selectors
  @features = $db-&gt;features(-name =&gt; $name,
                            -type =&gt; $types,
                            -seq_id =&gt; $seqid,
                            -start  =&gt; $start,
                            -end    =&gt; $end,
                            -attributes =&gt; $attributes);
  # ...using an iterator
  my $iterator = $db-&gt;get_seq_stream(-name =&gt; $name,
                                     -type =&gt; $types,
                                     -seq_id =&gt; $seqid,
                                     -start  =&gt; $start,
                                     -end    =&gt; $end,
                                     -attributes =&gt; $attributes);
  while (my $feature = $iterator-&gt;next_seq) {
    # do something with the feature
  }
  # ...limiting the search to a particular region
  my $segment  = $db-&gt;segment('Chr1',5000=&gt;6000);
  my @features = $segment-&gt;features(-type=&gt;['mRNA','match']);
  # what feature types are defined in the database?
  my @types    = $db-&gt;types;
  # getting &amp; storing sequence information
  # Warning: this returns a string, and not a PrimarySeq object
  $db-&gt;insert_sequence('Chr1','GATCCCCCGGGATTCCAAAA...');
  my $sequence = $db-&gt;fetch_sequence('Chr1',5000=&gt;6000);
  # create a new feature in the database
  my $feature = $db-&gt;new_feature(-primary_tag =&gt; 'mRNA',
                                 -seq_id      =&gt; 'chr3',
                                 -start      =&gt; 10000,
                                 -end        =&gt; 11000);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::SeqFeature::Store::berkeleydb is the Berkeleydb adaptor for Bio::DB::SeqFeature::Store. You will not create it directly, but instead use Bio::DB::SeqFeature::Store-&gt;<b>new()</b> to do so.</p>
<p>See Bio::DB::SeqFeature::Store for complete usage instructions.</p> <h3>Using the berkeleydb adaptor</h3>
<p>The Berkeley database consists of a series of Berkeleydb index files, and a couple of special purpose indexes. You can create the index files from scratch by creating a new database and calling <b>new_feature()</b> repeatedly, you can create the database and then bulk populate it using the GFF3 loader, or you can monitor a directory of preexisting GFF3 and FASTA files and rebuild the indexes whenever one or more of the fields changes. The last mode is probably the most convenient. Note that the indexer will only pay attention to files that end with .gff3, .wig and .fa.</p>
<dl> 
<dt>The <b>new()</b> constructor</dt> 
<dd>The <b>new()</b> constructor method all the arguments recognized by Bio::DB::SeqFeature::Store, and a few additional ones. <p>Standard arguments:</p>  <pre> Name               Value
 ----               -----
 -adaptor           The name of the Adaptor class (default DBI::mysql)
 -serializer        The name of the serializer class (default Storable)
 -index_subfeatures Whether or not to make subfeatures searchable
                    (default true)
 -cache             Activate LRU caching feature -- size of cache
 -compress          Compresses features before storing them in database
                    using Compress::Zlib
    </pre> <p>Adaptor-specific arguments</p>  <pre> Name               Value
 ----               -----
 -dsn               Where the index files are stored
 -dir               Where the source (GFF3, FASTA) files are stored
 -autoindex         An alias for -dir.
 -write             Pass true to open the index files for writing.
 -create            Pass true to create the index files if they don't exist
                    (implies -write=&gt;1)
 -locking           Use advisory locking to avoid one process trying to read
                    from the database while another is updating it (may not
                    work properly over NFS).
 -temp              Pass true to create temporary index files that will
                    be deleted once the script exits.
 -verbose           Pass true to report autoindexing operations on STDERR.
                    (default is true).
    </pre> <p>Examples:</p> <p>To create an empty database which will be populated using calls to <b>store()</b> or <b>new_feature()</b>, or which will be bulk-loaded using the GFF3 loader:</p>  <pre>  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dsn     =&gt; '/var/databases/fly4.3',
                                             -create  =&gt; 1);
    </pre> <p>To open a preexisting database in read-only mode:</p>  <pre>  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dsn     =&gt; '/var/databases/fly4.3');
    </pre> <p>To open a preexisting database in read/write (update) mode:</p>  <pre>  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dsn     =&gt; '/var/databases/fly4.3',
                                             -write   =&gt; 1);
    </pre> <p>To monitor a set of GFF3 and FASTA files located in a directory and create/update the database indexes as needed. The indexes will be stored in a new subdirectory named &quot;indexes&quot;:</p>  <pre>  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dir     =&gt; '/var/databases/fly4.3');
    </pre> <p>As above, but store the source files and index files in separate directories:</p>  <pre>  $db     = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'berkeleydb',
                                             -dsn     =&gt; '/var/databases/fly4.3',
                                             -dir     =&gt; '/home/gff3_files/fly4.3');
    </pre> <p>To be indexed, files must end with one of .gff3 (GFF3 format), .fa (FASTA format) or .wig (WIG format).</p> <p><b>-autoindex</b> is an alias for <b>-dir</b>.</p> <p>You should specify <b>-locking</b> in a multiuser environment, including the case in which the database is being used by a web server at the same time another user might be updating it.</p> </dd>
</dl>
<p>See Bio::DB::SeqFeature::Store for all the access methods supported by this adaptor. The various methods for storing and updating features and sequences into the database are supported, but there is no locking. If two processes try to update the same database simultaneously, the database will likely become corrupted.</p> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::Store::memory, Bio::DB::SeqFeature::Store::DBI::mysql,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
