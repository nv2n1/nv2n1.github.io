---
title: "Bio::SeqIO::tinyseq(3)"
name: "bio-seqio-tinyseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqio-tinyseq/"
description: "Bio::SeqIO::tinyseq – reading/writing sequences in NCBI TinySeq format"
---

<p>Bio::SeqIO::tinyseq – reading/writing sequences in NCBI TinySeq format</p> <h2>SYNOPSIS</h2>
<p>Do not use this module directly; use the SeqIO handler system:</p><pre><code>  $stream = Bio::SeqIO-&gt;new( -file =&gt; $filename, -format =&gt; 'tinyseq' );
  while ( my $seq = $stream-&gt;next_seq ) {
    ....
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object reads and writes Bio::Seq objects to and from TinySeq XML format. A TinySeq is a lightweight XML file of sequence information, analgous to FASTA format.</p>
<p>See &lt;https://www.ncbi.nlm.nih.gov/dtd/NCBI_TSeq.mod.dtd&gt; for the DTD.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>SEE ALSO</h2>
<p>Bio::SeqIO, Bio::Seq.</p> <h2>AUTHOR</h2>
<p>Donald Jackson, &lt;donald.jackson@bms.com&gt;</p>
<p>Parts of this module and the test script were patterned after Sheldon McKay's Bio::SeqIO::game. If it breaks, however, it's my fault not his ;).</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_seq</h3>
<pre>  Title   : next_seq
  Usage   : $seq = $stream-&gt;next_seq()
  Function: returns the next sequence in the stream
  Returns : Bio::Seq object
  Args    : NONE
</pre> <h3>write_seq</h3>
<pre>  Title   : write_seq
  Usage   : $seq = $stream-&gt;write_seq(@sequence_objects); undef $stream
  Function: outputs one or more sequence objects as TinySeq XML
  Returns : 1 on success
  Args    : one or more sequence objects as TinySeq XML
</pre>
<p>Because the TSeq dtd includes closing tags after all sets are written, the output will not be complete until the program terminates or the object is forced out of scope (see <b>close_writer()</b>). May not perfectly reproduce TSeq_sid element for all sequences</p> <h3>_get_seqs</h3>
<pre>  Title   : _get_seqs
  Usage   : Internal function - use next_seq() instead
  Function: parses the XML and creates Bio::Seq objects
  Returns : 1 on success
  Args    : NONE
</pre>
<p>Currently stores all sequence objects into memory. I will work on do more of a stream-based approach</p> <h3>_get_species</h3>
<pre>  Title   : _get_species
  Usage   : Internal function
  Function: gets a Bio::Species object from cache or creates as needed
  Returns : a Bio::Species object on success, undef on failure
  Args    : a classification string (eg 'Homo sapiens') and
            a NCBI taxon id (optional)
</pre>
<p>Objects are cached for parsing multiple sequence files.</p> <h3>_create_species</h3>
<pre>  Title   : _create_species
  Usage   : Internal function
  Function: creates a Bio::Species object
  Returns : a Bio::Species object on success, undef on failure
  Args    : a classification string (eg 'Homo sapiens') and
                  a NCBI taxon id (optional)
</pre> <h3>_assign_identifier</h3>
<pre>  Title   : _assign_identifier
  Usage   : Internal function
  Function: looks for sequence accession
  Returns : 1 on success
  Args    : NONE
</pre>
<p>NCBI puts refseq accessions in TSeq_sid, others in TSeq_accver.</p> <h3>_convert_seqtype</h3>
<pre>  Title   : _convert_seqtype
  Usage   : Internal function
  Function: maps Bio::Seq::alphabet() values [dna/rna/protein] onto
            TSeq_seqtype values [protein/nucleotide]
</pre> <h3>_get_idstring</h3>
<pre>  Title   : _get_idstring
  Usage   : Internal function
  Function: parse accession and version info from TSeq_accver
            or TSeq_sid
</pre> <h3>_get_writer</h3>
<pre>  Title   : _get_writer
  Usage   : Internal function
  Function: instantiate XML::Writer object if needed,
                  output initial XML
</pre> <h3>close_writer</h3>
<pre>  Title   : close_writer
  Usage   : $self-&gt;close_writer()
  Function: terminate XML output
  Args    : NONE
  Returns : 1 on success
</pre>
<p>Called automatically by DESTROY when object goes out of scope</p>
