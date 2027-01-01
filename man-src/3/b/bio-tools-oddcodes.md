---
title: "Bio::Tools::OddCodes(3)"
name: "bio-tools-oddcodes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-oddcodes/"
description: "Bio::Tools::OddCodes – Object holding alternative alphabet coding for one protein sequence"
---

<p>Bio::Tools::OddCodes – Object holding alternative alphabet coding for one protein sequence</p> <h2>SYNOPSIS</h2>
<pre><code>  # Take a sequence object from eg, an inputstream, and creates an
  # object for the purposes of rewriting that sequence in another
  # alphabet.  These are abbreviated amino acid sequence alphabets,
  # designed to simplify the statistical aspects of analysing protein
  # sequences, by reducing the combinatorial explosion of the
  # 20-letter alphabet.  These abbreviated alphabets range in size
  # from 2 to 8.
  # Creating the OddCodes object, eg:
        my $inputstream = Bio::SeqIO-&gt;new( '-file' =&gt; "seqfile",
                                           '-format' =&gt; 'Fasta');
        my $seqobj = $inputstream-&gt;next_seq();
        my $oddcode_obj = Bio::Tools::Oddcodes-&gt;new(-seq =&gt; $seqobj);
  # or:
        my $seqobj = Bio::PrimarySeq-&gt;new
              (-seq=&gt;'[cut and paste a sequence here]',
               -alphabet =&gt; 'protein',
               -id =&gt; 'test');
        my $oddcode_obj  =  Bio::Tools::OddCodes-&gt;new(-seq =&gt; $seqobj);
  # do the alternative coding, returning the answer as a reference to
  # a string
        my $output = $oddcode_obj-&gt;structural();
        my $output = $oddcode_obj-&gt;chemical();
        my $output = $oddcode_obj-&gt;functional();
        my $output = $oddcode_obj-&gt;charge();
        my $output = $oddcode_obj-&gt;hydrophobic();
        my $output = $oddcode_obj-&gt;Dayhoff();
        my $output = $oddcode_obj-&gt;Sneath();
        my $output = $oddcode_obj-&gt;Stanfel();
  # display sequence in new form, eg:
        my $new_coding = $$output;
        print "\n$new_coding";</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Tools::Oddcodes is a welterweight object for rewriting a protein sequence in an alternative alphabet. Eight of these are provided, ranging from the the 2-letter hydrophobic alphabet, to the 8-letter chemical alphabet. These are useful for the statistical analysis of protein sequences since they can partially avoid the combinatorial explosion produced by the full 20-letter alphabet (eg. 400 dimers, 8000 trimers etc.)</p>
<p>The objects will print out a warning if the input sequence is not a protein. If you know what you are doing, you can silence the warning by setting <b>verbose()</b> to a negative value.</p>
<p>See SYNOPSIS above for object creation code.</p> <h2>REFERENCES</h2>
<p>Stanfel LE (1996) A new approach to clustering the amino acids. J. theor. Biol. 183, 195-205.</p>
<p>Karlin S, Ost F and Blaisdell BE (1989) Patterns in DNA and amino acid sequences and their statistical significance. Chapter 6 of: Mathematical Methods for DNA Sequences. Waterman MS (ed.) CRC Press, Boca Raton , FL.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Derek Gatherer</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>structural</h3>
<pre> Title   : structural
 Usage   : $output = $oddcode_obj-&gt;structural();
 Function: turns amino acid sequence into 3-letter structural alphabet
         : A (ambivalent), E (external), I (internal)
 Example : a sequence ACDEFGH will become AAEEIAE
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>functional</h3>
<pre> Title   : functional
 Usage   : $output = $oddcode_obj-&gt;functional();
 Function: turns amino acid sequence into 4-letter functional alphabet
         : A (acidic), C (basic), H (hydrophobic), P (polar)
 Example : a sequence ACDEFGH will become HPAAHHC
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>hydrophobic</h3>
<pre> Title   : hydrophobic
 Usage   : $output = $oddcode_obj-&gt;hydrophobic();
 Function: turns amino acid sequence into 2-letter hydrophobicity alphabet
         : O (hydrophobic), I (hydrophilic)
 Example : a sequence ACDEFGH will become OIIIOII
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>Dayhoff</h3>
<pre> Title   : Dayhoff
 Usage   : $output = $oddcode_obj-&gt;Dayhoff();
 Function: turns amino acid sequence into 6-letter Dayhoff alphabet
 Example : a sequence ACDEFGH will become CADDGCE
         : A (=C),   C (=AGPST), D (=DENQ),
         : E (=HKR), F (=ILMV),  G (=FWY)
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>Sneath</h3>
<pre> Title   : Sneath
 Usage   : $output = $oddcode_obj-&gt;Sneath();
 Function: turns amino acid sequence into 7-letter Sneath alphabet
 Example : a sequence ACDEFGH will become CEFFHCF
         : A (=ILV), C (=AGP), D (=MNQ), E (=CST),
         : F (=DE),  G (=KR),  H (=FHWY)
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>Stanfel</h3>
<pre> Title   : Stanfel
 Usage   : $output = $oddcode_obj-&gt;Stanfel();
 Function: turns amino acid sequence into 4-letter Stanfel alphabet
 Example : a sequence ACDEFGH will become AACCDAE
         : A (=ACGILMPSTV), C (=DENQ), D (=FWY), E (=HKR)
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>chemical</h3>
<pre> Title   : chemical
 Usage   : $output = $oddcode_obj-&gt;chemical();
 Function: turns amino acid sequence into 8-letter chemical alphabet
         : A (acidic), L (aliphatic), M (amide), R (aromatic)
         : C (basic),  H (hydroxyl),  I (imino), S (sulphur)
 Example : a sequence ACDEFGH will become LSAARAC
 Returns : Reference to the new sequence string
 Args    : none
</pre> <h3>charge</h3>
<pre> Title   : charge
 Usage   : $output = $oddcode_obj-&gt;charge();
 Function: turns amino acid sequence into 3-letter charge alphabet
 Example : a sequence ACDEFGH will become NNAANNC
         : A (negative; NOT anode), C (positive; NOT cathode), N (neutral)
 Returns : Reference to the new sequence string
 Args    : none
</pre>
