---
title: "Bio::Variation::AAReverseMutate(3)"
name: "bio-variation-aareversemutate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-aareversemutate/"
description: "Bio::Variation::AAReverseMutate – point mutation and codon information from single amino acid changes"
---

<p>Bio::Variation::AAReverseMutate – point mutation and codon <br/> information from single amino acid changes</p> <h2>SYNOPSIS</h2>
<pre><code>    $aamut = Bio::Variation::AAReverseMutate-&gt;new
                 (-aa_ori =&gt; 'F', 
                  -aa_mut =&gt; 'S',
                  -codon_ori =&gt; 'ttc', # optional
                  -codon_table =&gt; '3'  # defaults to 1
                  );
   @points = $aamut-&gt;each_Variant;
   if (scalar @points &gt; 0 ) {
       foreach $rnachange ( @points ) {
           # $rnachange is a Bio::Variation::RNAChange object
           print " ", $rnachange-&gt;allele_ori-&gt;seq, "&gt;", 
           $rnachange-&gt;allele_mut-&gt;seq, " in ",
           $rnachange-&gt;codon_ori, "&gt;", $rnachange-&gt;codon_mut,
           " at position ", $rnachange-&gt;codon_pos, "\n";
       }
   } else  {
       print "No point mutations possible\n",
   }</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Variation::AAReverseMutate objects take in reference and mutated amino acid information and deduces potential point mutations at RNA level leading to this change. The choice can be further limited by letting the object know what is the the codon in the reference sequence. The results are returned as Bio::Variation::RNAChange objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email: heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>aa_ori</h3>
<pre> Title   : aa_ori
 Usage   : $obj-&gt;aa_ori();
 Function: 
            Sets and returns original aa sequence.  If value is not
            set, returns false. 
            Amino acid sequences are stored in upper case characters,
            others in lower case.
 Example : 
 Returns : string
 Args    : single character amino acid code
</pre> <h3>aa_mut</h3>
<pre> Title   : aa_mut
 Usage   : $obj-&gt;aa_mut();
 Function: 
            Sets and returns the mutated allele sequence.  If value is not
            set, returns false. 
 Example : 
 Returns : string
 Args    : single character amino acid code
</pre> <h3>codon_ori</h3>
<pre> Title   : codon_ori
 Usage   : $obj-&gt;codon_ori();
 Function: 
            Sets and returns codon_ori triplet.  If value is not set,
            returns false.  The string has to be three characters
            long. The character content is not checked.
 Example : 
 Returns : string
 Args    : string
</pre> <h3>codon_table</h3>
<pre> Title   : codon_table
 Usage   : $obj-&gt;codon_table();
 Function: 
            Sets and returns the codon table id of the RNA
            If value is not set, returns 1, 'universal' code, as the default.
 Example : 
 Returns : integer
 Args    : none if get, the new value if set
</pre> <h3>each_Variant</h3>
<pre> Title   : each_Variant
 Usage   : $obj-&gt;each_Variant();
 Function: 
            Returns a list of Variants.
 Example : 
 Returns : list of Variants
 Args    : none
</pre>
