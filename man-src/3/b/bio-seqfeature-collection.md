---
title: "Bio::SeqFeature::Collection(3)"
name: "bio-seqfeature-collection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-collection/"
description: "Bio::SeqFeature::Collection – A container class for SeqFeatures suitable for performing operations such as finding features within a range, that match a certain feature type, etc."
---

<p>Bio::SeqFeature::Collection – A container class for SeqFeatures suitable for performing operations such as finding features within a range, that match a certain feature type, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqFeature::Collection;
  use Bio::Location::Simple;
  use Bio::Tools::GFF;
  use Bio::Root::IO;
  use File::Spec;
  # let's first input some features
  my $gffio = Bio::Tools::GFF-&gt;new(-file =&gt; File::Spec-&gt;catfile
                                 ("t","data","myco_sites.gff"),
                                 -gff_version =&gt; 2);
  my @features = ();
  # loop over the input stream
  while(my $feature = $gffio-&gt;next_feature()) {
      # do something with feature
      push @features, $feature;
  }
  $gffio-&gt;close();
  # build the Collection object
  my $col = Bio::SeqFeature::Collection-&gt;new();
  # add these features to the object
  my $totaladded = $col-&gt;add_features(\@features);
  my @subset = $col-&gt;features_in_range(-start =&gt; 1,
                                     -end =&gt; 25000,
                                     -strand =&gt; 1,
                                     -contain =&gt; 0);
  # subset should have 18 entries for this dataset
  print "size is ", scalar @subset, "\n";
  @subset = $col-&gt;features_in_range(-range =&gt; Bio::Location::Simple-&gt;new
                                  (-start =&gt; 70000,
                                   -end =&gt; 150000,
                                   -strand =&gt; -1),
                                  -contain =&gt; 1,
                                  -strandmatch =&gt; 'strong');
  # subset should have 22 entries for this dataset
  print "size is ", scalar @subset, "\n";
  print "total number of features in collection is ",
         $col-&gt;feature_count(),"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object will efficiently allow one for query subsets of ranges within a large collection of sequence features (in fact the objects just have to be Bio::RangeI compliant). This is done by the creation of bins which are stored in order in a B-Tree data structure as provided by the DB_File interface to the Berkeley DB.</p>
<p>This is based on work done by Lincoln for storage in a mysql instance - this is intended to be an embedded in-memory implementation for easily querying for subsets of a large range set.</p>
<p>Collections can be made persistent by keeping the indexfile and passing in the -keep flag like this:</p>

<pre>  my $collection = Bio::SeqFeature::Collection-&gt;new(-keep =&gt; 1,
                                                   -file =&gt; 'col.idx');
  $collaction-&gt;add_features(\@features);
  undef $collection;
  # To reuse this collection, next time you initialize a Collection object
  # specify the filename and the index will be reused.
  $collection = Bio::SeqFeature::Collection-&gt;new(-keep =&gt; 1,
                                                -file =&gt; 'col.idx');
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Using code and strategy developed by Lincoln Stein (lstein@cshl.org) in Bio::DB::GFF implementation. Credit also to Lincoln for suggesting using Storable to serialize features rather than my previous implementation which kept the features in memory.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SeqFeature::Collection-&gt;new();
 Function: Builds a new Bio::SeqFeature::Collection object
 Returns : Bio::SeqFeature::Collection
 Args    :
           -minbin        minimum value to use for binning
                          (default is 100,000,000)
           -maxbin        maximum value to use for binning
                          (default is 1,000)
           -file          filename to store/read the
                          BTREE from rather than an in-memory structure
                          (default is false and in-memory).
           -keep          boolean, will not remove index file on
                          object destruction.
           -features      Array ref of features to add initially
</pre> <h3>add_features</h3>
<pre> Title   : add_features
 Usage   : $collection-&gt;add_features(\@features);
 Function:
 Returns : number of features added
 Args    : arrayref of Bio::SeqFeatureI objects to index
</pre> <h3>features_in_range</h3>
<pre> Title   : features_in_range
 Usage   : my @features = $collection-&gt;features_in_range($range)
 Function: Retrieves a list of features which were contained or overlap the
           the requested range (see Args for way to specify overlap or
                                only those containe)d
 Returns : List of Bio::SeqFeatureI objects
 Args    : -range =&gt; Bio::RangeI object defining range to search,
           OR
           -start  =&gt; start,
           -end    =&gt; end,
           -strand  =&gt; strand
           -contain =&gt; boolean - true if feature must be completely
                       contained with range
                       OR false if should include features that simply overlap
                       the range. Default: true.
           -strandmatch =&gt;  'strong',  ranges must have the same strand
                            'weak',    ranges must have the same
                                           strand or no strand
                            'ignore', ignore strand information
                           Default. 'ignore'.
</pre> <h3>remove_features</h3>
<pre> Title   : remove_features
 Usage   : $collection-&gt;remove_features(\@array)
 Function: Removes the requested sequence features (based on features
           which have the same location)
 Returns : Number of features removed
 Args    : Arrayref of Bio::RangeI objects
</pre> <h3>get_all_features</h3>
<pre> Title   : get_all_features
 Usage   : my @f = $col-&gt;get_all_features()
 Function: Return all the features stored in this collection (Could be large)
 Returns : Array of Bio::RangeI objects
 Args    : None
</pre> <h3>min_bin</h3>
<pre> Title   : min_bin
 Usage   : my $minbin= $self-&gt;min_bin;
 Function: Get/Set the minimum value to use for binning
 Returns : integer
 Args    : [optional] minimum bin value
</pre> <h3>max_bin</h3>
<pre> Title   : max_bin
 Usage   : my $maxbin= $self-&gt;max_bin;
 Function: Get/Set the maximum value to use for binning
 Returns : integer
 Args    : [optional] maximum bin value
</pre> <h3>feature_count</h3>
<pre> Title   : feature_count
 Usage   : my $c = $col-&gt;feature_count()
 Function: Retrieve the total number of features in the collection
 Returns : integer
 Args    : none
</pre> <h3>indexfile</h3>
<pre> Title   : indexfile
 Usage   : $obj-&gt;indexfile($newval)
 Function: Get/set the filename where index is kept
 Returns : value of indexfile (a filename string)
 Args    : on set, new value (a filename string )
</pre> <h3>keep</h3>
<pre> Title   : keep
 Usage   : $obj-&gt;keep($newval)
 Function: Get/set boolean flag to keep the indexfile after
           exiting program
 Example :
 Returns : value of keep (boolean)
 Args    : on set, new value (boolean)
</pre>
