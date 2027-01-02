---
title: "Bio::DB::SeqFeature::Store::memory(3)"
name: "bio-db-seqfeature-store-memory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-store-memory/"
description: "Bio::DB::SeqFeature::Store::memory – In-memory implementation of Bio::DB::SeqFeature::Store"
---

<p>Bio::DB::SeqFeature::Store::memory -- In-memory implementation of Bio::DB::SeqFeature::Store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::SeqFeature::Store;
  # Open the sequence database
  my $db      = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'memory',
                                                 -dsn     =&gt; '/var/databases/test');
  # search... by id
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
  # getting &amp; storing sequence information
  # Warning: this returns a string, and not a PrimarySeq object
  $db-&gt;insert_sequence('Chr1','GATCCCCCGGGATTCCAAAA...');
  my $sequence = $db-&gt;fetch_sequence('Chr1',5000=&gt;6000);
  # what feature types are defined in the database?
  my @types    = $db-&gt;types;
  # create a new feature in the database
  my $feature = $db-&gt;new_feature(-primary_tag =&gt; 'mRNA',
                                 -seq_id      =&gt; 'chr3',
                                 -start      =&gt; 10000,
                                 -end        =&gt; 11000);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::SeqFeature::Store::memory is the in-memory adaptor for Bio::DB::SeqFeature::Store. You will not create it directly, but instead use Bio::DB::SeqFeature::Store-&gt;<b>new()</b> to do so.</p>
<p>See Bio::DB::SeqFeature::Store for complete usage instructions.</p> <h3>Using the memory adaptor</h3>
<p>Before using the memory adaptor, populate a readable-directory on the file system with annotation and/or sequence files. The annotation files must be in GFF3 format, and sholud end in the extension .gff or .gff3. They may be compressed with &quot;compress&quot;, &quot;gzip&quot; or &quot;bzip2&quot; (in which case the appropriate compression extension must be present as well.)</p>
<p>You may include sequence data inline in the GFF3 files, or put the sequence data in one or more separate FASTA-format files. These files must end with .fa or .fasta and may be compressed. Because of the way the adaptor works, you will get much better performance if you keep the sequence data in separate FASTA files.</p>
<p>Initialize the database using the -dsn option. This should point to the directory creating the annotation and sequence files, or to a single GFF3 file. Examples:</p>

<pre>  # load all GFF3 and FASTA files located in /var/databases/test directory
  $db  = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'memory',
                                          -dsn     =&gt; '/var/databases/test');
  # load the data in a single compressed GFF3 file located at
  # /usr/annotations/worm.gf33.gz
  $db  = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'memory',
                                          -dsn     =&gt; '/usr/annotations/worm.gff3.gz');
</pre>
<p>For compatibility with the Bio::DB::GFF memory adaptor, -gff is recognized as an alias for -dsn.</p>
<p>See Bio::DB::SeqFeature::Store for all the access methods supported by this adaptor. The various methods for storing and updating features and sequences into the database are supported, including GFF3 loading support, but since this is an in-memory adaptor all changes you make will be lost when the script exits.</p> <h3>types</h3>
<pre> Title   : types
 Usage   : @type_list = $db-&gt;types
 Function: Get all the types in the database
 Returns : array of Bio::DB::GFF::Typename objects (arrayref in scalar context)
 Args    : none
 Status  : public
</pre> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::Store::berkeleydb, Bio::DB::SeqFeature::Store::DBI::mysql</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
