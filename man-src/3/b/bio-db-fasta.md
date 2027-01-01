---
title: "Bio::DB::Fasta(3)"
name: "bio-db-fasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-fasta/"
description: "Bio::DB::Fasta – Fast indexed access to fasta files"
---

<p>Bio::DB::Fasta – Fast indexed access to fasta files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::DB::Fasta;
  # Create database from a directory of Fasta files
  my $db       = Bio::DB::Fasta-&gt;new('/path/to/fasta/files/');
  my @ids      = $db-&gt;get_all_primary_ids;
  # Simple access
  my $seqstr   = $db-&gt;seq('CHROMOSOME_I', 4_000_000 =&gt; 4_100_000);
  my $revseq   = $db-&gt;seq('CHROMOSOME_I', 4_100_000 =&gt; 4_000_000);
  my $length   = $db-&gt;length('CHROMOSOME_I');
  my $header   = $db-&gt;header('CHROMOSOME_I');
  my $alphabet = $db-&gt;alphabet('CHROMOSOME_I');
  # Access to sequence objects. See Bio::PrimarySeqI.
  my $seq     = $db-&gt;get_Seq_by_id('CHROMOSOME_I');
  my $seqstr  = $seq-&gt;seq;
  my $subseq  = $seq-&gt;subseq(4_000_000 =&gt; 4_100_000);
  my $trunc   = $seq-&gt;trunc(4_000_000 =&gt; 4_100_000);
  my $length  = $seq-&gt;length;
  # Loop through sequence objects
  my $stream  = $db-&gt;get_PrimarySeq_stream;
  while (my $seq = $stream-&gt;next_seq) {
    # Bio::PrimarySeqI stuff
  }
  # Filehandle access
  my $fh = Bio::DB::Fasta-&gt;newFh('/path/to/fasta/files/');
  while (my $seq = &lt;$fh&gt;) {
    # Bio::PrimarySeqI stuff
  }
  # Tied hash access
  tie %sequences,'Bio::DB::Fasta','/path/to/fasta/files/';
  print $sequences{'CHROMOSOME_I:1,20000'};</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::Fasta provides indexed access to a single Fasta file, several files, or a directory of files. It provides persistent random access to each sequence entry (either as a Bio::PrimarySeqI-compliant object or a string), and to subsequences within each entry, allowing you to retrieve portions of very large sequences without bringing the entire sequence into memory. Bio::DB::Fasta is based on Bio::DB::IndexedBase. See this module's documentation for details.</p>
<p>The Fasta files may contain any combination of nucleotide and protein sequences; during indexing the module guesses the molecular type. Entries may have any line length up to 65,536 characters, and different line lengths are allowed in the same file. However, within a sequence entry, all lines must be the same length except for the last. An error will be thrown if this is not the case.</p>
<p>The module uses /^&gt;(\S+)/ to extract the primary ID of each sequence from the Fasta header. See -makeid in Bio::DB::IndexedBase to pass a callback routine to reversibly modify this primary ID, e.g. if you wish to extract a specific portion of the gi|gb|abc|xyz GenBank IDs.</p> <h2>DATABASE CREATION AND INDEXING</h2>
<p>The object-oriented constructor is <b>new()</b>, the filehandle constructor is <b>newFh()</b> and the tied hash constructor is <b>tie()</b>. They all allow one to index a single Fasta file, several files, or a directory of files. See Bio::DB::IndexedBase.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::IndexedBase</p>
<p>Bio::DB::Qual</p>
<p>Bio::PrimarySeqI</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p>
<p>For BioPerl-style access, the following methods are provided:</p> <h3>get_Seq_by_id</h3>
<pre> Title   : get_Seq_by_id, get_Seq_by_acc, get_Seq_by_primary_id
 Usage   : my $seq = $db-&gt;get_Seq_by_id($id);
 Function: Given an ID, fetch the corresponding sequence from the database.
 Returns : A Bio::PrimarySeq::Fasta object (Bio::PrimarySeqI compliant)
           Note that to save resource, Bio::PrimarySeq::Fasta sequence objects
           only load the sequence string into memory when requested using seq().
           See L&lt;Bio::PrimarySeqI&gt; for methods provided by the sequence objects
           returned from get_Seq_by_id() and get_PrimarySeq_stream().
 Args    : ID
</pre> <h3>get_PrimarySeq_stream</h3>
<pre> Title   : get_PrimarySeq_stream
 Usage   : my $stream = $db-&gt;get_PrimarySeq_stream();
 Function: Get a stream of Bio::PrimarySeq::Fasta objects. The stream supports a
           single method, next_seq(). Each call to next_seq() returns a new
           Bio::PrimarySeq::Fasta sequence object, until no more sequences remain.
 Returns : A Bio::DB::Indexed::Stream object
 Args    : None
</pre> <h2></h2>
<p>For simple access, the following methods are provided:</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $db = Bio::DB::Fasta-&gt;new( $path, %options);
 Function: Initialize a new database object. When indexing a directory, files
           ending in .fa,fasta,fast,dna,fna,faa,fsa are indexed by default.
 Returns : A new Bio::DB::Fasta object.
 Args    : A single file, or path to dir, or arrayref of files
           Optional arguments: see Bio::DB::IndexedBase
</pre> <h3>seq</h3>
<pre> Title   : seq, sequence, subseq
 Usage   : # Entire sequence string
           my $seqstr    = $db-&gt;seq($id);
           # Subsequence
           my $subseqstr = $db-&gt;seq($id, $start, $stop, $strand);
           # or...
           my $subseqstr = $db-&gt;seq($compound_id);
 Function: Get a subseq of a sequence from the database. For your convenience,
           the sequence to extract can be specified with any of the following
           compound IDs:
              $db-&gt;seq(&quot;$id:$start,$stop&quot;)
              $db-&gt;seq(&quot;$id:$start..$stop&quot;)
              $db-&gt;seq(&quot;$id:$start-$stop&quot;)
              $db-&gt;seq(&quot;$id:$start,$stop/$strand&quot;)
              $db-&gt;seq(&quot;$id:$start..$stop/$strand&quot;)
              $db-&gt;seq(&quot;$id:$start-$stop/$strand&quot;)
              $db-&gt;seq(&quot;$id/$strand&quot;)
           In the case of DNA or RNA sequence, if $stop is less than $start,
           then the reverse complement of the sequence is returned. Avoid using
           it if possible since this goes against Bio::Seq conventions.
 Returns : A string
 Args    : ID of sequence to retrieve
             or
           Compound ID of subsequence to fetch
             or
           ID, optional start (defaults to 1), optional end (defaults to length
           of sequence) and optional strand (defaults to 1).
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $length = $qualdb-&gt;length($id);
 Function: Get the number of residues in the indicated sequence.
 Returns : Number
 Args    : ID of entry
</pre> <h3>header</h3>
<pre> Title   : header
 Usage   : my $header = $db-&gt;header($id);
 Function: Get the header line (ID and description fields) of the specified
           sequence.
 Returns : String
 Args    : ID of sequence
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : my $alphabet = $db-&gt;alphabet($id);
 Function: Get the molecular type of the indicated sequence: dna, rna or protein
 Returns : String
 Args    : ID of sequence
</pre>
