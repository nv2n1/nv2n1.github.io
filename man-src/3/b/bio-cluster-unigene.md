---
title: "Bio::Cluster::UniGene(3)"
name: "bio-cluster-unigene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-cluster-unigene/"
description: "Bio::Cluster::UniGene – UniGene object"
---

<p>Bio::Cluster::UniGene – UniGene object</p> <h2>SYNOPSIS</h2>
<pre><code>        use Bio::Cluster::UniGene;
        use Bio::ClusterIO;
        $stream  = Bio::ClusterIO-&gt;new('-file' =&gt; "Hs.data",
                                       '-format' =&gt; "unigene");
        # note: we quote -format to keep older perl's from complaining.
        while ( my $in = $stream-&gt;next_cluster() ) {
                print $in-&gt;unigene_id() . "\n";
                while ( my $sequence = $in-&gt;next_seq() ) {
                        print $sequence-&gt;accession_number() . "\n";
                }
       }</code></pre><h2>DESCRIPTION</h2>
<p>This UniGene object implements the Bio::Cluster::UniGeneI interface for the representation if UniGene clusters in Bioperl. It is returned by the Bio::ClusterIO parser for unigene format and contains all the data associated with one UniGene record.</p>
<p>This class implements several interfaces and hence can be used wherever instances of such interfaces are expected. In particular, the interfaces are Bio::ClusterI as the base interface for all cluster representations, and in addition Bio::IdentifiableI and Bio::DescribableI.</p>
<p>The following lists the UniGene specific methods that are available (see below for details). Be aware next_XXX iterators take a snapshot of the array property when they are first called, and this snapshot is not reset until the iterator is exhausted. Hence, once called you need to exhaust the iterator to see any changes that have been made to the property in the meantime. You will usually want to use the non-iterator equivalents and loop over the elements yourself.</p>
<p><b>new()</b> - standard new call</p>
<p><b>unigene_id()</b> - set/get unigene_id</p>
<p><b>title()</b> - set/get title (description)</p>
<p><b>gene()</b> - set/get gene</p>
<p><b>cytoband()</b> - set/get cytoband</p>
<p><b>mgi()</b> - set/get mgi</p>
<p><b>locuslink()</b> - set/get locuslink</p>
<p><b>homol()</b> - set/get homologene</p>
<p><b>gnm_terminus()</b> - set/get gnm_terminus</p>
<p><b>scount()</b> - set/get scount</p>
<p><b>express()</b> - set/get express, currently takes/returns a reference to an array of expressed tissues</p>
<p><b>next_express()</b> - returns the next tissue expression from the expressed tissue array</p>
<p><b>chromosome()</b> - set/get chromosome, currently takes/returns a reference to an array of chromosome lines</p>
<p><b>next_chromosome()</b> - returns the next chromosome line from the array of chromosome lines</p>
<p><b>sts()</b> - set/get sts, currently takes/returns a reference to an array of sts lines</p>
<p><b>next_sts()</b> - returns the next sts line from the array of sts lines</p>
<p><b>txmap()</b> - set/get txmap, currently takes/returns a reference to an array of txmap lines</p>
<p><b>next_txmap()</b> - returns the next txmap line from the array of txmap lines</p>
<p><b>protsim()</b> - set/get protsim, currently takes/returns a reference to an array of protsim lines</p>
<p><b>next_protsim()</b> - returns the next protsim line from the array of protsim lines</p>
<p><b>sequences()</b> - set/get sequence, currently takes/returns a reference to an array of references to seq info</p>
<p><b>next_seq()</b> - returns a Seq object that currently only contains an accession number</p> <h2>Implemented Interfaces</h2>
<p>This class implementes the following interfaces.</p>
<dl> 
<dt>Bio::Cluster::UniGeneI</dt> 
<dd>This includes implementing Bio::ClusterI.</dd> 
<dt>Bio::IdentifiableI</dt> 
 
<dt>Bio::DescribableI</dt> 
 
<dt>Bio::AnnotatableI</dt> 
 
<dt>Bio::Factory::SequenceStreamI</dt> 

</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Andrew Macgregor</h2>
<p>Email andrew at cbbc.murdoch.edu.au</p> <h2>CONTRIBUTORS</h2>
<p>Hilmar Lapp, hlapp at gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a &quot;_&quot;.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : used by ClusterIO
 Returns : a new Bio::Cluster::Unigene object
</pre> <h2>Bio::Cluster::UniGeneI methods</h2> <h3>unigene_id</h3>
<pre> Title   : unigene_id
 Usage   : unigene_id();
 Function: Returns the unigene_id associated with the object.
 Example : $id = $unigene-&gt;unigene_id or $unigene-&gt;unigene_id($id)
 Returns : A string
 Args    : None or an id
</pre> <h3>title</h3>
<pre> Title   : title
 Usage   : title();
 Function: Returns the title associated with the object.
 Example : $title = $unigene-&gt;title or $unigene-&gt;title($title)
 Returns : A string
 Args    : None or a title
</pre> <h3>gene</h3>
<pre> Title   : gene
 Usage   : gene();
 Function: Returns the gene associated with the object.
 Example : $gene = $unigene-&gt;gene or $unigene-&gt;gene($gene)
 Returns : A string
 Args    : None or a gene
</pre> <h3>cytoband</h3>
<pre> Title   : cytoband
 Usage   : cytoband();
 Function: Returns the cytoband associated with the object.
 Example : $cytoband = $unigene-&gt;cytoband or $unigene-&gt;cytoband($cytoband)
 Returns : A string
 Args    : None or a cytoband
</pre> <h3>mgi</h3>
<pre> Title   : mgi
 Usage   : mgi();
 Function: Returns the mgi associated with the object.
 Example : $mgi = $unigene-&gt;mgi or $unigene-&gt;mgi($mgi)
 Returns : A string
 Args    : None or a mgi
</pre> <h3>locuslink</h3>
<pre> Title   : locuslink
 Usage   : locuslink();
 Function: Returns or stores a reference to an array containing locuslink data.
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>homol</h3>
<pre> Title   : homol
 Usage   : homol();
 Function: Returns the homol entry associated with the object.
 Example : $homol = $unigene-&gt;homol or $unigene-&gt;homol($homol)
 Returns : A string
 Args    : None or a homol entry
</pre> <h3>restr_expr</h3>
<pre> Title   : restr_expr
 Usage   : restr_expr();
 Function: Returns the restr_expr entry associated with the object.
 Example : $restr_expr = $unigene-&gt;restr_expr or $unigene-&gt;restr_expr($restr_expr)
 Returns : A string
 Args    : None or a restr_expr entry
</pre> <h3>gnm_terminus</h3>
<pre> Title   : gnm_terminus
 Usage   : gnm_terminus();
 Function: Returns the gnm_terminus associated with the object.
 Example : $gnm_terminus = $unigene-&gt;gnm_terminus or
           $unigene-&gt;gnm_terminus($gnm_terminus)
 Returns : A string
 Args    : None or a gnm_terminus
</pre> <h3>scount</h3>
<pre> Title   : scount
 Usage   : scount();
 Function: Returns the scount associated with the object.
 Example : $scount = $unigene-&gt;scount or $unigene-&gt;scount($scount)
 Returns : A string
 Args    : None or a scount
</pre> <h3>express</h3>
<pre> Title   : express
 Usage   : express();
 Function: Returns or stores a reference to an array containing
           tissue expression data
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>chromosome</h3>
<pre> Title   : chromosome
 Usage   : chromosome();
 Function: Returns or stores a reference to an array containing
           chromosome lines
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>sts</h3>
<pre> Title   : sts
 Usage   : sts();
 Function: Returns or stores a reference to an array containing sts lines
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>txmap</h3>
<pre> Title   : txmap
 Usage   : txmap();
 Function: Returns or stores a reference to an array containing txmap lines
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>protsim</h3>
<pre> Title   : protsim
 Usage   : protsim();
 Function: Returns or stores a reference to an array containing protsim lines
           This should really only be used by ClusterIO, not directly
 Returns : An array reference
 Args    : None or an array reference
</pre> <h3>sequences</h3>
<pre> Title   : sequences
 Usage   : sequences();
 Function: Returns or stores a reference to an array containing
           sequence data.
           This is mostly reserved for ClusterIO parsers. You should
           use get_members() for get and add_member()/remove_members()
           for set.
 Returns : An array reference, or undef
 Args    : None or an array reference or undef
</pre> <h3>species</h3>
<pre> Title   : species
 Usage   : $obj-&gt;species($newval)
 Function: Get/set the species object for this Unigene cluster.
 Example :
 Returns : value of species (a L&lt;Bio::Species&gt; object)
 Args    : on set, new value (a L&lt;Bio::Species&gt; object or
           the binomial name, or undef, optional)
</pre> <h2>Bio::ClusterI methods</h2> <h3>display_id</h3>
<pre> Title   : display_id
 Usage   :
 Function: Get/set the display name or identifier for the cluster
           This is aliased to unigene_id().
 Returns : a string
 Args    : optional, on set the display ID ( a string)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : Bio::ClusterI-&gt;description(&quot;POLYUBIQUITIN&quot;)
 Function: get/set for the consensus description of the cluster
           This is aliased to title().
 Returns : the description string
 Args    : Optional the description string
</pre> <h3>size</h3>
<pre> Title   : size
 Usage   : Bio::ClusterI-&gt;size();
 Function: get for the size of the family,
           calculated from the number of members
           This is aliased to scount().
 Returns : the size of the cluster
 Args    :
</pre> <h3>cluster_score</h3>
<pre> Title   : cluster_score
 Usage   : $cluster -&gt;cluster_score(100);
 Function: get/set for cluster_score which
           represent the score in which the clustering
           algorithm assigns to this cluster.
           For UniGene clusters, there really is no cluster score that
           would come with the data. However, we provide an
           implementation here so that you can score UniGene clusters
           if you want to.
 Returns : a number
 Args    : optionally, on set a number
</pre> <h3>get_members</h3>
<pre> Title   : get_members
 Usage   : Bio::ClusterI-&gt;get_members(($seq1, $seq2));
 Function: retrieve the members of the family by some criteria
           Will return all members if no criteria are provided.
           At this time this implementation does not support
           specifying criteria and will always return all members.
 Returns : the array of members
 Args    :
</pre> <h2>Annotatable view at the object properties</h2> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : $obj-&gt;annotation($newval)
 Function: Get/set the L&lt;Bio::AnnotationCollectionI&gt; object for
           this UniGene cluster.
           Many attributes of this class are actually stored within
           the annotation collection object as L&lt;Bio::AnnotationI&gt;
           compliant objects, so you can conveniently access them
           through the same interface as you would e.g. access
           L&lt;Bio::SeqI&gt; annotation properties.
           If you call this method in set mode and replace the
           annotation collection with another one you should know
           exactly what you are doing.
 Example :
 Returns : a L&lt;Bio::AnnotationCollectionI&gt; compliant object
 Args    : on set, new value (a L&lt;Bio::AnnotationCollectionI&gt;
           compliant object or undef, optional)
</pre> <h2>Implementation specific methods</h2>
<pre> These are mostly for adding/removing to array properties, and for
 methods with special functionality.
</pre> <h3>add_member</h3>
<pre> Title   : add_member
 Usage   :
 Function: Adds a member object to the list of members.
 Example :
 Returns : TRUE if the new member was successfully added, and FALSE
           otherwise.
 Args    : The member to add.
</pre> <h3>remove_members</h3>
<pre> Title   : remove_members
 Usage   :
 Function: Remove the list of members for this cluster such that the
           member list is undefined afterwards (as opposed to zero members).
 Example :
 Returns : the previous list of members
 Args    : none
</pre> <h3>next_locuslink</h3>
<pre> Title   : next_locuslink
 Usage   : next_locuslink();
 Function: Returns the next locuslink from an array referred
           to using $obj-&gt;{'locuslink'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $locuslink = $in-&gt;next_locuslink() ) {
                                print &quot;$locuslink\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h3>next_express</h3>
<pre> Title   : next_express
 Usage   : next_express();
 Function: Returns the next tissue from an array referred
           to using $obj-&gt;{'express'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $express = $in-&gt;next_express() ) {
                                print &quot;$express\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h3>next_chromosome</h3>
<pre> Title   : next_chromosome
 Usage   : next_chromosome();
 Function: Returns the next chromosome line from an array referred
           to using $obj-&gt;{'chromosome'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $chromosome = $in-&gt;next_chromosome() ) {
                                print &quot;$chromosome\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h3>next_protsim</h3>
<pre> Title   : next_protsim
 Usage   : next_protsim();
 Function: Returns the next protsim line from an array referred
           to using $obj-&gt;{'protsim'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $protsim = $in-&gt;next_protsim() ) {
                                print &quot;$protsim\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h3>next_sts</h3>
<pre> Title   : next_sts
 Usage   : next_sts();
 Function: Returns the next sts line from an array referred
           to using $obj-&gt;{'sts'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $sts = $in-&gt;next_sts() ) {
                                print &quot;$sts\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h3>next_txmap</h3>
<pre> Title   : next_txmap
 Usage   : next_txmap();
 Function: Returns the next txmap line from an array
           referred to using $obj-&gt;{'txmap'}
           If you call this iterator again after it returned undef, it
           will re-cycle through the list of elements. Changes in the
           underlying array property while you loop over this iterator
           will not be reflected until you exhaust the iterator.
 Example :      while ( my $tsmap = $in-&gt;next_txmap() ) {
                                print &quot;$txmap\n&quot;;
                        }
 Returns : String
 Args    : None
</pre> <h2>Bio::IdentifiableI methods</h2> <h3>object_id</h3>
<pre> Title   : object_id
 Usage   : $string    = $obj-&gt;object_id()
 Function: a string which represents the stable primary identifier
           in this namespace of this object. For DNA sequences this
           is its accession_number, similarly for protein sequences
           This is aliased to unigene_id().
 Returns : A scalar
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $version    = $obj-&gt;version()
 Function: a number which differentiates between versions of
           the same object. Higher numbers are considered to be
           later and more relevant, but a single object described
           the same identifier should represent the same concept
           Unigene clusters usually won't have a version, so this
           will be mostly undefined.
 Returns : A number
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>authority</h3>
<pre> Title   : authority
 Usage   : $authority    = $obj-&gt;authority()
 Function: a string which represents the organisation which
           granted the namespace, written as the DNS name for
           organisation (eg, wormbase.org)
 Returns : A scalar
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>namespace</h3>
<pre> Title   : namespace
 Usage   : $string    = $obj-&gt;namespace()
 Function: A string representing the name space this identifier
           is valid in, often the database name or the name
           describing the collection
 Returns : A scalar
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>Bio::DescribableI methods</h2> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : $string    = $obj-&gt;display_name()
 Function: A string which is what should be displayed to the user
           the string should have no spaces (ideally, though a cautious
           user of this interface would not assume this) and should be
           less than thirty characters (though again, double checking
           this is a good idea)
           This is aliased to unigene_id().
 Returns : A scalar
 Status  : Virtual
</pre> <h3><b>description()</b></h3>
<pre> Title   : description
 Usage   : $string    = $obj-&gt;description()
 Function: A text string suitable for displaying to the user a
           description. This string is likely to have spaces, but
           should not have any newlines or formatting - just plain
           text. The string should not be greater than 255 characters
           and clients can feel justified at truncating strings at 255
           characters for the purposes of display
           This is already demanded by Bio::ClusterI and hence is
           present anyway.
 Returns : A scalar
</pre> <h2>Bio::Factory::SequenceStreamI methods</h2> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : next_seq();
 Function: Returns the next seq as a Seq object as defined by
           $seq-&gt;sequence_factory(),
           at present an empty Bio::Seq::RichSeq object with
           just the accession_number() and pid() set
           This iterator will not exhaust the array of member
           sequences. If you call next_seq() again after it returned
           undef, it will re-cycle through the list of member
           sequences.
 Example :  while ( my $sequence = $in-&gt;next_seq() ) {
             print $sequence-&gt;accession_number() . &quot;\n&quot;;
            }
 Returns : Bio::PrimarySeqI object
 Args    : None
</pre> <h3>sequence_factory</h3>
<pre> Title   : sequence_factory
 Usage   : $seqio-&gt;sequence_factory($seqfactory)
 Function: Get/Set the Bio::Factory::SequenceFactoryI
 Returns : Bio::Factory::SequenceFactoryI
 Args    : [optional] Bio::Factory::SequenceFactoryI
</pre> <h2>Private methods</h2> <h3>_annotation_value</h3>
<pre> Title   : _annotation_value
 Usage   :
 Function: Private method.
 Example :
 Returns : the value (a string)
 Args    : annotation key (a string)
           on set, annotation value (a string)
</pre> <h3>_annotation_value_ary</h3>
<pre> Title   : _annotation_value_ary
 Usage   :
 Function: Private method.
 Example :
 Returns : reference to the array of values
 Args    : annotation key (a string)
           on set, reference to an array holding the values
</pre> <h3>_annotation_dblink</h3>
<pre> Title   : _annotation_dblink
 Usage   :
 Function: Private method.
 Example :
 Returns : array of accessions for the given database (namespace)
 Args    : annotation key (a string)
           dbname (a string) (optional on get, mandatory on set)
           on set, accession or ID (a string), and version
</pre> <h3>_remove_dblink</h3>
<pre> Title   : _remove_dblink
 Usage   :
 Function: Private method.
 Example :
 Returns : array of accessions for the given database (namespace)
 Args    : annotation key (a string)
           dbname (a string) (optional)
</pre>
