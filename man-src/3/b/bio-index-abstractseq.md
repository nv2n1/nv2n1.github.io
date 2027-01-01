---
title: "Bio::Index::AbstractSeq(3)"
name: "bio-index-abstractseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-index-abstractseq/"
description: "Bio::Index::AbstractSeq – base class for AbstractSeq"
---

<p>Bio::Index::AbstractSeq – base class for AbstractSeq</p> <h2>SYNOPSIS</h2>
<pre><code>  # Make a new sequence file indexing package
  package MyShinyNewIndexer;
  use base qw(Bio::Index::AbstractSeq);
  # Now provide the necessary methods...</code></pre><h2>DESCRIPTION</h2>
<p>Provides a common base class for multiple sequence files built using the Bio::Index::Abstract system, and provides a Bio::DB::SeqI interface.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>SEE ALSO</h2>
<p>Bio::Index::Abstract, which provides dbm indexing for flat files of any type, containing sequence or not. Bio::Index::AbstractSeq inherits from Bio::Index::Abstract</p> <h3>_file_format</h3>
<pre> Title   : _file_format
 Usage   : $self-&gt;_file_format
 Function: Derived classes should override this
           method (it throws an exception here)
           to give the file format of the files used
 Example :
 Returns : 
 Args    :
</pre> <h3>fetch</h3>
<pre>  Title   : fetch
  Usage   : $index-&gt;fetch( $id )
  Function: Returns a Bio::Seq object from the index
  Example : $seq = $index-&gt;fetch( 'dJ67B12' )
  Returns : Bio::Seq object
  Args    : ID
</pre> <h3>_get_SeqIO_object</h3>
<pre>  Title   : _get_SeqIO_object
  Usage   : $index-&gt;_get_SeqIO_object( $file )
  Function: Returns a Bio::SeqIO object for the file
  Example : $seq = $index-&gt;_get_SeqIO_object( 0 )
  Returns : Bio::SeqIO object
  Args    : File number (an integer)
</pre> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id()
 Function: retrieves a sequence object, identically to
           -&gt;fetch, but here behaving as a Bio::DB::BioSeqI
 Returns : new Bio::Seq object
 Args    : string represents the id
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc()
 Function: retrieves a sequence object, identically to
           -&gt;fetch, but here behaving as a Bio::DB::BioSeqI
 Returns : new Bio::Seq object
 Args    : string represents the accession number
</pre> <h3>get_PrimarySeq_stream</h3>
<pre> Title   : get_PrimarySeq_stream
 Usage   : $stream = get_PrimarySeq_stream
 Function: Makes a Bio::DB::SeqStreamI compliant object
           which provides a single method, next_primary_seq
 Returns : Bio::DB::SeqStreamI
 Args    : none
</pre> <h3>get_all_primary_ids</h3>
<pre> Title   : get_all_primary_ids
 Usage   : @ids = $seqdb-&gt;get_all_primary_ids()
 Function: gives an array of all the primary_ids of the 
           sequence objects in the database. These
           maybe ids (display style) or accession numbers
           or something else completely different - they
           *are not* meaningful outside of this database
           implementation.
 Example :
 Returns : an array of strings
 Args    : none
</pre> <h3>get_Seq_by_primary_id</h3>
<pre> Title   : get_Seq_by_primary_id
 Usage   : $seq = $db-&gt;get_Seq_by_primary_id($primary_id_string);
 Function: Gets a Bio::Seq object by the primary id. The primary
           id in these cases has to come from $db-&gt;get_all_primary_ids.
           There is no other way to get (or guess) the primary_ids
           in a database.
           The other possibility is to get Bio::PrimarySeqI objects
           via the get_PrimarySeq_stream and the primary_id field
           on these objects are specified as the ids to use here.
 Returns : A Bio::Seq object
 Args    : primary id (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre>
