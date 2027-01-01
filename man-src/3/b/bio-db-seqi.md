---
title: "Bio::DB::SeqI(3)"
name: "bio-db-seqi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqi/"
description: "Bio::DB::SeqI – Abstract Interface for Sequence databases"
---

<p>Bio::DB::SeqI – Abstract Interface for Sequence databases</p> <h2>SYNOPSIS</h2>
<pre><code>   # get a Bio::DB::SeqI somehow
   $seq = $seqdb-&gt;get_Seq_by_id('some-id');
   $seq = $seqdb-&gt;get_Seq_by_acc('some-accession-number');
   @ids = $seqdb-&gt;get_all_ids();
   $stream = $seqdb-&gt;get_PrimarySeq_stream();
   while((my $seq = $stream-&gt;next_seq()) {
      # $seq is a PrimarySeqI compliant object
   }</code></pre><h2>DESCRIPTION</h2>
<p>Abstract interface for a sequence database</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Methods inherited from Bio::DB::RandomAccessI</h2> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id
 Usage   : $seq = $db-&gt;get_Seq_by_id('ROA1_HUMAN')
 Function: Gets a Bio::Seq object by its name
 Returns : a Bio::Seq object
 Args    : the id (as a string) of a sequence
 Throws  : &quot;id does not exist&quot; exception
</pre> <h3>get_Seq_by_acc</h3>
<pre> Title   : get_Seq_by_acc
 Usage   : $seq = $db-&gt;get_Seq_by_acc('X77802');
 Function: Gets a Bio::Seq object by accession number
 Returns : A Bio::Seq object
 Args    : accession number (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre> <h3>get_Seq_by_version</h3>
<pre> Title   : get_Seq_by_version
 Usage   : $seq = $db-&gt;get_Seq_by_version('X77802.1');
 Function: Gets a Bio::Seq object by sequence version
 Returns : A Bio::Seq object
 Args    : accession.version (as a string)
 Throws  : &quot;acc.version does not exist&quot; exception
</pre> <h2>Methods [that were] specific for Bio::DB::SeqI</h2> <h3>get_PrimarySeq_stream</h3>
<pre> Title   : get_PrimarySeq_stream
 Usage   : $stream = get_PrimarySeq_stream
 Function: Makes a Bio::SeqIO compliant object
           which provides a single method, next_seq
 Returns : Bio::SeqIO
 Args    : none
</pre> <h3>get_all_primary_ids</h3>
<pre> Title   : get_all_ids
 Usage   : @ids = $seqdb-&gt;get_all_primary_ids()
 Function: gives an array of all the primary_ids of the 
           sequence objects in the database. These
           may be ids (display style) or accession numbers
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
 Args    : accession number (as a string)
 Throws  : &quot;acc does not exist&quot; exception
</pre>
