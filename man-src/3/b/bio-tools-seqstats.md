---
title: "Bio::Tools::SeqStats(3)"
name: "bio-tools-seqstats"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-seqstats/"
description: "Bio::Tools::SeqStats – Object holding statistics for one particular sequence"
---

<p>Bio::Tools::SeqStats – Object holding statistics for one particular sequence</p> <h2>SYNOPSIS</h2>
<pre><code>  # build a primary nucleic acid or protein sequence object somehow
  # then build a statistics object from the sequence object
  $seqobj = Bio::PrimarySeq-&gt;new(-seq      =&gt; 'ACTGTGGCGTCAACTG',
                                 -alphabet =&gt; 'dna',
                                 -id       =&gt; 'test');
  $seq_stats  =  Bio::Tools::SeqStats-&gt;new(-seq =&gt; $seqobj);
  # obtain a hash of counts of each type of monomer
  # (i.e. amino or nucleic acid)
  print "\nMonomer counts using statistics object\n";
  $seq_stats  =  Bio::Tools::SeqStats-&gt;new(-seq=&gt;$seqobj);
  $hash_ref = $seq_stats-&gt;count_monomers();  # e.g. for DNA sequence
  foreach $base (sort keys %$hash_ref) {
      print "Number of bases of type ", $base, "= ", 
         %$hash_ref-&gt;{$base},"\n";
  }
  # obtain the count directly without creating a new statistics object
  print "\nMonomer counts without statistics object\n";
  $hash_ref = Bio::Tools::SeqStats-&gt;count_monomers($seqobj);
  foreach $base (sort keys %$hash_ref) {
      print "Number of bases of type ", $base, "= ", 
         %$hash_ref-&gt;{$base},"\n";
  }
  # obtain hash of counts of each type of codon in a nucleic acid sequence
  print "\nCodon counts using statistics object\n";
  $hash_ref = $seq_stats-&gt; count_codons();  # for nucleic acid sequence
  foreach $base (sort keys %$hash_ref) {
      print "Number of codons of type ", $base, "= ", 
         %$hash_ref-&gt;{$base},"\n";
  }
  #  or
  print "\nCodon counts without statistics object\n";
  $hash_ref = Bio::Tools::SeqStats-&gt;count_codons($seqobj);
  foreach $base (sort keys %$hash_ref) {
      print "Number of codons of type ", $base, "= ", 
         %$hash_ref-&gt;{$base},"\n";
  }
  # Obtain the molecular weight of a sequence. Since the sequence 
  # may contain ambiguous monomers, the molecular weight is returned 
  # as a (reference to) a two element array containing greatest lower 
  # bound (GLB) and least upper bound (LUB) of the molecular weight
  $weight = $seq_stats-&gt;get_mol_wt();
  print "\nMolecular weight (using statistics object) of sequence ", 
          $seqobj-&gt;id(), " is between ", $$weight[0], " and " ,
          $$weight[1], "\n";
  #  or
  $weight = Bio::Tools::SeqStats-&gt;get_mol_wt($seqobj);
  print "\nMolecular weight (without statistics object) of sequence ", 
        $seqobj-&gt;id(), " is between ", $$weight[0], " and " ,
        $$weight[1], "\n";
  # Calculate mean Kyte-Doolittle hydropathicity (aka "gravy" score)
  my $prot = Bio::PrimarySeq-&gt;new(-seq=&gt;'MSFVLVAPDMLATAAADVVQIGSAVSAGS',
                                  -alphabet=&gt;'protein');
  my $gravy = Bio::Tools::SeqStats-&gt;hydropathicity($seqobj);
  print "might be hydropathic" if $gravy &gt; 1;</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::SeqStats is a lightweight object for the calculation of simple statistical and numerical properties of a sequence. By &quot;lightweight&quot; I mean that only &quot;primary&quot; sequences are handled by the object. The calling script needs to create the appropriate primary sequence to be passed to SeqStats if statistics on a sequence feature are required. Similarly if a codon count is desired for a frame-shifted sequence and/or a negative strand sequence, the calling script needs to create that sequence and pass it to the SeqStats object.</p>
<p>Nota that nucleotide sequences in bioperl do not strictly separate RNA and DNA sequences. By convention, sequences from RNA molecules are shown as is they were DNA. Objects are supposed to make the distinction when needed. This class is one of the few where this distinctions needs to be made. Internally, it changes all Ts into Us before weight and monomer count.</p>
<p>SeqStats can be called in two distinct manners. If only a single computation is required on a given sequence object, the method can be called easily using the SeqStats object directly:</p>

<pre>  $weight = Bio::Tools::SeqStats-&gt;get_mol_wt($seqobj);
</pre>
<p>Alternately, if several computations will be required on a given sequence object, an &quot;instance&quot; statistics object can be constructed and used for the method calls:</p>

<pre>  $seq_stats = Bio::Tools::SeqStats-&gt;new($seqobj);
  $monomers = $seq_stats-&gt;count_monomers();
  $codons = $seq_stats-&gt;count_codons();
  $weight = $seq_stats-&gt;get_mol_wt();
  $gravy = $seq_stats-&gt;hydropathicity();
</pre>
<p>As currently implemented the object can return the following values from a sequence:</p>
<ul> <li>The molecular weight of the sequence: <b>get_mol_wt()</b></li> <li>The number of each type of monomer present: <b>count_monomers()</b></li> <li>The number of each codon present in a nucleic acid sequence: <b>count_codons()</b></li> <li>The mean hydropathicity (&quot;gravy&quot; score) of a protein: <b>hydropathicity()</b></li>
</ul>
<p>For DNA and RNA sequences single-stranded weights are returned. The molecular weights are calculated for neutral, or not ionized, nucleic acids. The returned weight is the sum of the base-sugar-phosphate residues of the chain plus one weight of water to to account for the additional OH on the phosphate of the 5' residue and the additional H on the sugar ring of the 3' residue. Note that this leads to a difference of 18 in calculated molecular weights compared to some other available programs (e.g. Informax VectorNTI).</p>
<p>Note that since sequences may contain ambiguous monomers (e.g. &quot;M&quot;, meaning &quot;A&quot; or &quot;C&quot; in a nucleic acid sequence), the method get_mol_wt returns a two-element array containing the greatest lower bound and least upper bound of the molecule. For a sequence with no ambiguous monomers, the two elements of the returned array will be equal. The method <b>count_codons()</b> handles ambiguous bases by simply counting all ambiguous codons together and issuing a warning to that effect.</p> <h2>DEVELOPERS NOTES</h2>
<p>Ewan moved it from Bio::SeqStats to Bio::Tools::SeqStats</p>
<p>Heikki made tiny adjustments (+/- 0.01 daltons) to amino acid molecular weights to have the output match values in SWISS-PROT.</p>
<p>Torsten added hydropathicity calculation.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Peter Schattner</h2>
<p>Email schattner AT alum.mit.edu</p> <h2>CONTRIBUTOR - Torsten Seemann</h2>
<p>Email torsten.seemann AT infotech.monash.edu.au</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>count_monomers</h3>
<pre> Title   : count_monomers
 Usage   : $rcount = $seq_stats-&gt;count_monomers();
           or $rcount = $seq_stats-&gt;Bio::Tools::SeqStats-&gt;($seqobj);
 Function: Counts the number of each type of monomer (amino acid or
                base) in the sequence.
           Ts are counted as Us in RNA sequences.
 Example :
 Returns : Reference to a hash in which keys are letters of the
           genetic alphabet used and values are number of occurrences
           of the letter in the sequence.
 Args    : None or reference to sequence object
 Throws  : Throws an exception if type of sequence is unknown (ie amino
           or nucleic)or if unknown letter in alphabet. Ambiguous
           elements are allowed.
</pre> <h3>get_mol_wt</h3>
<pre> Title   : get_mol_wt
 Usage   : $wt = $seqobj-&gt;get_mol_wt() or
           $wt = Bio::Tools::SeqStats -&gt;get_mol_wt($seqobj);
 Function: Calculate molecular weight of sequence
           Ts are counted as Us in RNA sequences.
 Example :
 Returns : Reference to two element array containing lower and upper
           bounds of molecule molecular weight. For DNA and RNA
           sequences single-stranded weights are returned. If
           sequence contains no ambiguous elements, both entries in
           array are equal to molecular weight of molecule.
 Args    : None or reference to sequence object
 Throws  : Exception if type of sequence is unknown (ie not amino or
           nucleic) or if unknown letter in alphabet. Ambiguous
           elements are allowed.
</pre> <h3>count_codons</h3>
<pre> Title   : count_codons
 Usage   : $rcount = $seqstats-&gt;count_codons() or
           $rcount = Bio::Tools::SeqStats-&gt;count_codons($seqobj)
 Function: Counts the number of each type of codons for a dna or rna 
           sequence, starting at the 1st triple of the input sequence.
 Example :
 Returns : Reference to a hash in which keys are codons of the genetic
           alphabet used and values are number of occurrences of the
           codons in the sequence. All codons with &quot;ambiguous&quot; bases
           are counted together.
 Args    : None or sequence object
 Throws  : an exception if type of sequence is unknown or protein.
</pre> <h3>hydropathicity</h3>
<pre> Title   : hydropathicity
 Usage   : $gravy = $seqstats-&gt;hydropathicity(); or
           $gravy = Bio::Tools::SeqStats-&gt;hydropathicity($seqobj);
 Function: Calculates the mean Kyte-Doolittle hydropathicity for a
           protein sequence. Also known as the &quot;gravy&quot; score. Refer to 
           Kyte J., Doolittle R.F., J. Mol. Biol. 157:105-132(1982). 
 Example :
 Returns : float 
 Args    : None or reference to sequence object
 Throws  : an exception if type of sequence is not protein.
</pre> <h3>_is_alphabet_strict</h3>
<pre> Title   :  _is_alphabet_strict
 Usage   :
 Function: internal function to determine whether there are
           any ambiguous elements in the current sequence
 Example :
 Returns : 1 if strict alphabet is being used,
           0 if ambiguous elements are present
 Args    :
 Throws  : an exception if type of sequence is unknown (ie amino or
           nucleic) or if unknown letter in alphabet. Ambiguous
           monomers are allowed.
</pre> <h3>_print_data</h3>
<pre> Title   : _print_data
 Usage   : $seqobj-&gt;_print_data() or Bio::Tools::SeqStats-&gt;_print_data();
 Function: Displays dna / rna parameters (used for debugging)
 Returns : 1
 Args    : None
</pre>
<p>Used for debugging.</p>
