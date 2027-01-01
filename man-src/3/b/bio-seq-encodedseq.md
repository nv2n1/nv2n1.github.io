---
title: "Bio::Seq::EncodedSeq(3)"
name: "bio-seq-encodedseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-encodedseq/"
description: "Bio::Seq::EncodedSeq – subtype of Bio::LocatableSeq to store DNA that encodes a protein"
---

<p>Bio::Seq::EncodedSeq – subtype of Bio::LocatableSeq to store DNA that encodes a protein</p> <h2>SYNOPSIS</h2>
<pre><code>  $obj = Bio::Seq::EncodedSeq-&gt;new( -seq      =&gt; $dna,
                                    -encoding =&gt; "CCCCCCCIIIIICCCCC",
                                    -start    =&gt; 1,
                                    -strand   =&gt; 1,
                                    -length   =&gt; 17 );
  # splice out (and possibly revcomp) the coding sequence
  $cds = obj-&gt;cds;
  # obtain the protein translation of the sequence
  $prot = $obj-&gt;translate;
  # other access/inspection routines as with Bio::LocatableSeq and
  # Bio::SeqI; note that coordinates are relative only to the DNA
  # sequence, not it's implicit encoded protein sequence.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Seq::EncodedSeq is a Bio::LocatableSeq object that holds a DNA sequence as well as information about the coding potential of that DNA sequence. It is meant to be useful in an alignment context, where the DNA may contain frameshifts, gaps and/or introns, or in describing the transcript of a gene. An EncodedSeq provides the ability to access the &quot;spliced&quot; coding sequence, meaning that all introns and gaps are removed, and any frameshifts are adjusted to provide a &quot;clean&quot; CDS.</p>
<p>In order to make simultaneous use of either the DNA or the implicit encoded protein sequence coordinates, please see Bio::Coordinate::EncodingPair.</p> <h2>ENCODING</h2>
<p>We use the term &quot;encoding&quot; here to refer to the series of symbols that we use to identify which residues of a DNA sequence are protein-coding (i.e. part of a codon), intronic, part of a 5' or 3', frameshift &quot;mutations&quot;, etc. From this information, a Bio::Seq::EncodedSeq is able to &quot;figure out&quot; its translational CDS. There are two sets of coding characters, one termed &quot;implicit&quot; and one termed &quot;explicit&quot;.</p>
<p>The &quot;implicit&quot; encoding is a bit simpler than the &quot;explicit&quot; encoding: 'C' is used for any nucleotide that's part of a codon, 'U' for any UTR, etc. The full list is shown below:</p>

<pre> Code  Meaning
 ----  -------
  C    coding
  I    intronic
  U    untranslated
  G    gapped (for use in alignments)
  F    a &quot;forward&quot;, +1 frameshift
  B    a &quot;backward&quot;, -1 frameshift
</pre>
<p>The &quot;explicit&quot; encoding is just an expansion of the &quot;implicit&quot; encoding, to denote phase:</p>

<pre> Code  Meaning
 ----  -------
  C    coding, 1st codon position
  D    coding, 2nd codon position
  E    coding, 3rd codon position
  I    intronic, phase 0 (relative to intron begin)
  J    intronic, phase 1
  K    intronic, phase 2
  U    untranslated 3'UTR
  V    untranslated 5'UTR
  G    gapped (for use in alignments)
  F    a &quot;forward&quot;, +1 frameshift
  B    a &quot;backward&quot;, -1 frameshift
</pre>
<p>Note that the explicit coding is meant to provide easy access to position/phase specific nucleotides:</p>

<pre>  $obj = Bio::Seq::EncodedSeq-&gt;new(-seq =&gt; &quot;ACAATCAGACTACG...&quot;,
                                   -encoding =&gt; &quot;CCCCCCIII...&quot;
                                  );
  # fetch arrays of nucleotides at each codon position:
  my @pos1 = $obj-&gt;dnaseq(encoding =&gt; 'C', explicit =&gt; 1);
  my @pos2 = $obj-&gt;dnaseq(encoding =&gt; 'D');
  my @pos3 = $obj-&gt;dnaseq(encoding =&gt; 'E');
  # fetch arrays of &quot;3-1&quot; codon dinucleotides, useful for genomic
  # signature analyses without compounding influences of codon bias:
  my @pairs = $obj-&gt;dnaseq(encoding =&gt; 'EC');
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey</h2>
<p>Email amackey@virginia.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $obj = Bio::Seq::EncodedSeq-&gt;new(-seq      =&gt; &quot;AGTACGTGTCATG&quot;,
                                            -encoding =&gt; &quot;CCCCCCFCCCCCC&quot;,
                                            -id       =&gt; &quot;myseq&quot;,
                                            -start    =&gt; 1,
                                            -end      =&gt; 13,
                                            -strand   =&gt; 1
                                      );
 Function: creates a new Bio::Seq::EncodedSeq object from a supplied DNA
           sequence
 Returns : a new Bio::Seq::EncodedSeq object
 Args    : seq      - primary nucleotide sequence used to encode the
                      protein; note that any positions involved in a
                      gap ('G') or backward frameshift ('B') should
                      have one or more gap characters; if the encoding
                      specifies G or B, but no (or not enough) gap
                      characters exist, *they'll be added*; similarly,
                      if there are gap characters without a
                      corresponding G or B encoding, G's will be
                      inserted into the encoding.  This allows some
                      flexibility in specifying your sequence and
                      coding without having to calculate a lot of the
                      encoding for yourself.
           encoding - a string of characters (see Encoding Table)
                      describing backwards frameshifts implied by the
                      encoding but not present in the sequence will be
                      added (as '-'s) to the sequence.  If not
                      supplied, it will be assumed that all positions
                      are coding (C).  Encoding may include either
                      implicit phase encoding characters (i.e. &quot;CCC&quot;)
                      and/or explicit encoding characters (i.e. &quot;CDE&quot;).
                      Additionally, prefixed numbers may be used to
                      denote repetition (i.e. &quot;27C3I28C&quot;).
                      Alternatively, encoding may be a hashref
                      datastructure, with encoding characters as keys
                      and Bio::LocationI objects (or arrayrefs of
                      Bio::LocationI objects) as values, e.g.:
                      { C =&gt; [ Bio::Location::Simple-&gt;new(1,9),
                               Bio::Location::Simple-&gt;new(11,13) ],
                        F =&gt; Bio::Location::Simple-&gt;new(10,10),
                      } # same as &quot;CCCCCCCCCFCCC&quot;
                      Note that if the location ranges overlap, the
                      behavior of the encoding will be undefined
                      (well, it will be defined, but only according to
                      the order in which the hash keys are read, which
                      is basically undefined ... just don't do that).
           id, start, end, strand - as with Bio::LocatableSeq; note
                      that the coordinates are relative to the
                      encoding DNA sequence, not the implicit protein
                      sequence.  If strand is reversed, then the
                      encoding is assumed to be relative to the
                      reverse strand as well.
</pre> <h3>encoding</h3>
<pre> Title   : encoding
 Usage   : $obj-&gt;encoding(&quot;CCCCCC&quot;);
           $obj-&gt;encoding( -encoding =&gt; { I =&gt; $location } );
           $enc = $obj-&gt;encoding(-explicit =&gt; 1);
           $enc = $obj-&gt;encoding(&quot;CCCCCC&quot;, -explicit =&gt; 1);
           $enc = $obj-&gt;encoding(-location =&gt; $location,
                                 -explicit =&gt; 1,
                                 -absolute =&gt; 1 );
 Function: get/set the objects encoding, either globally or by location(s).
 Returns : the (possibly new) encoding string.
 Args    : encoding - see the encoding argument to the new() function.
           explicit - whether or not to return explicit phase
                      information in the coding (i.e. &quot;CCC&quot; becomes
                      &quot;CDE&quot;, &quot;III&quot; becomes &quot;IJK&quot;, etc); defaults to 0.
           location - optional; location to get/set the encoding.
                      Defaults to the entire sequence.
           absolute - whether or not the locational elements (either
                      in the encoding hashref or the location
                      argument) are relative to the absolute start/end
                      of the Bio::LocatableSeq, or to the internal,
                      relative coordinate system (beginning at 1);
                      defaults to 0 (i.e. relative)
</pre> <h3>cds</h3>
<pre> Title   : cds
 Usage   : $cds = $obj-&gt;cds(-nogaps =&gt; 1);
 Function: obtain the &quot;spliced&quot; DNA sequence, by removing any
           nucleotides that participate in an UTR, forward frameshift
           or intron, and replacing any unknown nucleotide implied by
           a backward frameshift or gap with N's.
 Returns : a Bio::Seq::EncodedSeq object, with an encoding consisting only
           of &quot;CCCC..&quot;.
 Args    : nogaps - strip any gap characters (resulting from 'G' or 'B'
           encodings), rather than replacing them with N's.
</pre> <h3>translate</h3>
<pre> Title   : translate
 Usage   : $prot = $obj-&gt;translate(@args);
 Function: obtain the protein sequence encoded by the underlying DNA
           sequence; same as $obj-&gt;cds()-&gt;translate(@args).
 Returns : a Bio::PrimarySeq object.
 Args    : same as the translate() function of Bio::PrimarySeqI
</pre> <h3>protseq</h3>
<pre> Title   : seq
 Usage   : $protseq = $obj-&gt;protseq();
 Function: obtain the raw protein sequence encoded by the underlying
           DNA sequence; This is the same as calling
           $obj-&gt;translate()-&gt;seq();
 Returns : a string of single-letter amino acid codes
 Args :    same as the seq() function of Bio::PrimarySeq; note that this
           function may not be used to set the protein sequence; see
           the dnaseq() function for that.
</pre> <h3>dnaseq</h3>
<pre> Title   : dnaseq
 Usage   : $dnaseq = $obj-&gt;dnaseq();
           $obj-&gt;dnaseq(&quot;ACGTGTCGT&quot;, &quot;CCCCCCCCC&quot;);
           $obj-&gt;dnaseq(-seq      =&gt; &quot;ATG&quot;,
                        -encoding =&gt; &quot;CCC&quot;,
                        -location =&gt; $loc );
           @introns = $obj-&gt;$dnaseq(-encoding =&gt; 'I')
 Function: get/set the underlying DNA sequence; will overwrite any
           current DNA and/or encoding information present.
 Returns : a string of single-letter nucleotide codes, including any
           gaps implied by the encoding.
 Args    : seq      - the DNA sequence to be used as a replacement
           encoding - the encoding of the DNA sequence (see the new()
                      constructor); defaults to all 'C' if setting a
                      new DNA sequence.  If no new DNA sequence is
                      being provided, then the encoding is used as a
                      &quot;filter&quot; for which to return fragments of
                      non-overlapping DNA that match the encoding.
           location - optional, the location of the DNA sequence to
                      get/set; defaults to the entire sequence.
</pre>
