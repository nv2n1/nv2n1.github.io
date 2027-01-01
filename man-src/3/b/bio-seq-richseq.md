---
title: "Bio::Seq::RichSeq(3)"
name: "bio-seq-richseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-richseq/"
description: "Bio::Seq::RichSeq – Module implementing a sequence created from a rich sequence database entry"
---

<p>Bio::Seq::RichSeq – Module implementing a sequence created from a rich sequence database entry</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Seq::RichSeqI and documentation of methods.</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Bio::Seq::RichSeqI, an interface for sequences created from or created for entries from/of rich sequence databanks, like EMBL, GenBank, and SwissProt. Methods added to the Bio::SeqI interface therefore focus on databank-specific information. Note that not every rich databank format may use all of the properties provided.</p>
<p>For more information, please see the relevant</p> <h2>Implemented Interfaces</h2>
<p>This class implementes the following interfaces.</p>
<dl> 
<dt>Bio::Seq::RichSeqI</dt> 
<dd>Note that this includes implementing Bio::PrimarySeqI and Bio::SeqI, specifically via Bio::Seq and Bio::PrimarySeq. Please review the documentation for those modules on implementation details relevant to those interfaces, as well as the ones below.</dd> 
<dt>Bio::IdentifiableI</dt> 
 
<dt>Bio::DescribableI</dt> 
 
<dt>Bio::AnnotatableI</dt> 

</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $seq    = Bio::Seq::RichSeq-&gt;new( -seq =&gt; 'ATGGGGGTGGTGGTACCCT',
                                             -id  =&gt; 'human_id',
                                             -accession_number =&gt; 'AL000012',
                                            );
 Function: Returns a new seq object from
           basic constructors, being a string for the sequence
           and strings for id and accession_number
 Returns : a new Bio::Seq::RichSeq object
</pre> <h3>division</h3>
<pre> Title   : division
 Usage   : $obj-&gt;division($newval)
 Function: 
 Returns : value of division
 Args    : newvalue (optional)
</pre> <h3>molecule</h3>
<pre> Title   : molecule
 Usage   : $obj-&gt;molecule($newval)
 Function: 
 Returns : type of molecule (DNA, mRNA)
 Args    : newvalue (optional)
</pre> <h3>add_date</h3>
<pre> Title   : add_date
 Usage   : $self-&gt;add_date($datestr)
 Function: adds one or more dates
           This implementation stores dates as keyed annotation, the
           key being 'date_changed'. You can take advantage of this
           fact when accessing the annotation collection directly.
 Example :
 Returns : 
 Args    : a date string or an array of such strings
</pre> <h3>get_dates</h3>
<pre> Title   : get_dates
 Usage   : my @dates = $seq-&gt;get_dates;
 Function: Get the dates of the sequence (usually, when it was created and
           changed.
 Returns : an array of date strings
 Args    :
</pre> <h3>pid</h3>
<pre> Title   : pid
 Usage   : my $pid = $seq-&gt;pid();
 Function: Get (and set, depending on the implementation) the PID property
           for the sequence.
 Returns : a string
 Args    :
</pre> <h3>accession</h3>
<pre> Title   : accession
 Usage   : $obj-&gt;accession($newval)
 Function: Whilst the underlying sequence object does not 
           have an accession, so we need one here.
           In this implementation this is merely a synonym for
           accession_number().
 Example : 
 Returns : value of accession
 Args    : newvalue (optional)
</pre> <h3>add_secondary_accession</h3>
<pre> Title   : add_secondary_accession
 Usage   : $self-&gt;add_domment($ref)
 Function: adds a secondary_accession
           This implementation stores secondary accession numbers as
           keyed annotation, the key being 'secondary_accession'. You
           can take advantage of this fact when accessing the
           annotation collection directly.
 Example :
 Returns : 
 Args    : a string or an array of strings
</pre> <h3>get_secondary_accessions</h3>
<pre> Title   : get_secondary_accessions
 Usage   : my @acc = $seq-&gt;get_secondary_accessions();
 Function: Get the secondary accession numbers as strings.
 Returns : An array of strings
 Args    : none
</pre> <h3>seq_version</h3>
<pre> Title   : seq_version
 Usage   : $obj-&gt;seq_version($newval)
 Function: Get/set the sequence version
 Returns : value of seq_version (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
 Note    : this differs from Bio::PrimarySeq version() in that this explicitly
           refers to the sequence record version one would find in a typical
           sequence file.
</pre> <h3>add_keyword</h3>
<pre> Title   : add_keyword
 Usage   : $obj-&gt;add_keyword($newval)
 Function: Add a new keyword to the annotation of the sequence.
           This implementation stores keywords as keyed annotation,
           the key being 'keyword'. You can take advantage of this
           fact when accessing the annotation collection directly.
 Returns : 
 Args    : value to be added (optional) (a string)
</pre> <h3>get_keywords</h3>
<pre> Title   : get_keywords
 Usage   : $obj-&gt;get_keywords($newval)
 Function: Get the keywords for this sequence as an array of strings.
 Returns : an array of strings
 Args    :
</pre> <h2>Private methods and synonyms for backward compatibility</h2> <h3>_add_annotation_value</h3>
<pre> Title   : _add_annotation_value
 Usage   :
 Function: Adds a value to the annotation collection under the specified
           key. Note that this is not a public method.
 Returns : 
 Args    : key (a string), value(s) (one or more scalars)
</pre> <h3>_get_annotation_values</h3>
<pre> Title   : _get_annotation_values
 Usage   :
 Function: Gets the values of a specific annotation as identified by the
           key from the annotation collection. Note that this is not a
           public method.
 Example :
 Returns : an array of strings
 Args    : the key (a string)
</pre>
