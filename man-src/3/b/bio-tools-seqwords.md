---
title: "Bio::Tools::SeqWords(3)"
name: "bio-tools-seqwords"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-seqwords/"
description: "Bio::Tools::SeqWords – Object holding n-mer statistics for a sequence"
---

<p>Bio::Tools::SeqWords – Object holding n-mer statistics for a sequence</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create the SeqWords object, e.g.:
  my $inputstream = Bio::SeqIO-&gt;new(-file =&gt; "seqfile", 
                                         -format =&gt; 'Fasta');
  my $seqobj = $inputstream-&gt;next_seq();
  my $seq_word = Bio::Tools::SeqWords-&gt;new(-seq =&gt; $seqobj);
  # Or:
  my $seqobj = Bio::PrimarySeq-&gt;new(-seq =&gt; "agggtttccc",
                                    -alphabet =&gt; 'dna',
                                    -id =&gt; 'test');
  my $seq_word  =  Bio::Tools::SeqWords-&gt;new(-seq =&gt; $seqobj);
  # obtain a hash of word counts, eg:
  my $hash_ref = $seq_stats-&gt;count_words($word_length);
  # display hash table, eg:
  my %hash = %$hash_ref;
  foreach my $key(sort keys %hash)
  {
    print "\n$key\t$hash{$key}";
  }
  # Or:
  my $hash_ref =
     Bio::Tools::SeqWords-&gt;count_words($seqobj,$word_length);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::SeqWords is a featherweight object for the calculation of n-mer word occurrences in a single sequence. It is envisaged that the object will be useful for construction of scripts which use n-mer word tables as the raw material for statistical calculations; for instance, hexamer frequency for the calculation of coding protential, or the calculation of periodicity in repetitive DNA. Triplet frequency is already handled by Bio::Tools::SeqStats (author: Peter Schattner).</p>
<p>There are a few possible applications for protein, e.g. hypothesised amino acid 7-mers in heat shock proteins, or proteins with multiple simple motifs. Sometimes these protein periodicities are best seen when the amino acid alphabet is truncated, e.g. Shulman alphabet. Since there are quite a few of these shortened alphabets, this module does not specify any particular alphabet.</p>
<p>See Synopsis above for object creation code.</p> <h3>Rationale</h3>
<p>Take a sequence object and create an object for the purposes of holding n-mer word statistics about that sequence. The sequence can be nucleic acid or protein.</p>
<p>In <b>count_words()</b> the words are counted in a non-overlapping manner, ie. in the style of a codon table, but with any word length.</p>
<p>In <b>count_overlap_words()</b> the words are counted in an overlapping manner.</p>
<p>For counts on opposite strand (DNA/RNA), a reverse complement method should be performed, and then the count repeated.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Derek Gatherer, in the loosest sense of the word 'author'. The general shape of the module is lifted directly from the SeqStat module of Peter Schattner. The central subroutine to count the words is adapted from original code provided by Dave Shivak, in response to a query on the bioperl mailing list. At least 2 other people provided alternative means (equally good but not used in the end) of performing the same calculation. Thanks to all for your assistance.</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich, jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>count_words</h3>
<pre> Title   : count_words
 Usage   : $word_count = $seq_stats-&gt;count_words($word_length)
                or 
           $word_count = $seq_stats-&gt;Bio::Tools::SeqWords-&gt;($seqobj,$word_length);
 Function: Counts non-overlapping words within a string, any alphabet is 
           used
 Example : a sequence ACCGTCCGT, counted at word length 4, will give the hash
           {ACCG =&gt; 1, TCCG =&gt; 1}
 Returns : Reference to a hash in which keys are words (any length) of the
           alphabet used and values are number of occurrences of the word 
           in the sequence.
 Args    : Word length as scalar and, reference to sequence object if
           required
           Throws an exception word length is not a positive integer
           or if word length is longer than the sequence.
</pre> <h3>count_overlap_words</h3>
<pre> Title   : count_overlap_words
 Usage   : $word_count = $word_obj-&gt;count_overlap_words($word_length);
 Function: Counts overlapping words within a string, any alphabet is used
 Example : A sequence ACCAACCA, counted at word length 4, will give the hash
                {ACCA=&gt;2, CCAA=&gt;1, CAAC=&gt;1, AACC=&gt;1}
 Returns : Reference to a hash in which keys are words (any length) of the 
           alphabet used and values are number of occurrences of the word in 
           the sequence.
 Args    : Word length as scalar
           Throws an exception if word length is not a positive integer
           or if word length is longer than the sequence.
</pre>
