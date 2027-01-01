---
title: "Bio::Seq::RichSeqI(3)"
name: "bio-seq-richseqi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-richseqi/"
description: "Bio::Seq::RichSeqI – interface for sequences from rich data sources, mostly databases"
---

<p>Bio::Seq::RichSeqI – interface for sequences from rich data sources, mostly databases</p> <h2>SYNOPSIS</h2>
<pre><code>    @secondary   = $richseq-&gt;get_secondary_accessions;
    $division    = $richseq-&gt;division;
    $mol         = $richseq-&gt;molecule;
    @dates       = $richseq-&gt;get_dates;
    $seq_version = $richseq-&gt;seq_version;
    $pid         = $richseq-&gt;pid;
    @keywords    = $richseq-&gt;get_keywords;</code></pre><h2>DESCRIPTION</h2>
<p>This interface extends the Bio::SeqI interface to give additional functionality to sequences with richer data sources, in particular from database sequences (EMBL, GenBank and Swissprot). For a general implementation, please see the documentation for Bio::Seq::RichSeq.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_secondary_accessions</h3>
<pre> Title   : get_secondary_accessions
 Usage   : 
 Function: Get the secondary accessions for a sequence.
           An implementation that allows modification of this array
           property should provide the methods add_secondary_accession
           and remove_secondary_accessions, with obvious purpose.
 Example :
 Returns : an array of strings
 Args    : none
</pre> <h3>division</h3>
<pre> Title   : division
 Usage   :
 Function: Get (and set, depending on the implementation) the division for
           a sequence.
           Examples from GenBank are PLN (plants), PRI (primates), etc.
 Example :
 Returns : a string
 Args    :
</pre> <h3>molecule</h3>
<pre> Title   : molecule
 Usage   :
 Function: Get (and set, depending on the implementation) the molecule
           type for the sequence.
           This is not necessarily the same as Bio::PrimarySeqI::alphabet(),
           because it is databank-specific.
 Example :
 Returns : a string
 Args    :
</pre> <h3>pid</h3>
<pre> Title   : pid
 Usage   :
 Function: Get (and set, depending on the implementation) the PID property
           for the sequence.
 Example :
 Returns : a string
 Args    :
</pre> <h3>get_dates</h3>
<pre> Title   : get_dates
 Usage   :
 Function: Get (and set, depending on the implementation) the dates the
           databank entry specified for the sequence
           An implementation that allows modification of this array
           property should provide the methods add_date and
           remove_dates, with obvious purpose.
 Example :
 Returns : an array of strings
 Args    :
</pre> <h3>seq_version</h3>
<pre> Title   : seq_version
 Usage   :
 Function: Get (and set, depending on the implementation) the version string
           of the sequence.
 Example :
 Returns : a string
 Args    :
 Note    : this differs from Bio::PrimarySeq version() in that this explicitly
           refers to the sequence record version one would find in a typical
           sequence file.  It is up to the implementation whether this is set
           separately or falls back to the more generic Bio::Seq::version()
</pre> <h3>get_keywords</h3>
<pre> Title   : get_keywords
 Usage   : $obj-&gt;get_keywords()
 Function: Get the keywords for this sequence object.
           An implementation that allows modification of this array
           property should provide the methods add_keyword and
           remove_keywords, with obvious purpose.
 Returns : an array of strings
 Args    :
</pre>
