---
title: "Bio::Variation::RNAChange(3)"
name: "bio-variation-rnachange"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-rnachange/"
description: "Bio::Variation::RNAChange – Sequence change class for RNA level"
---

<p>Bio::Variation::RNAChange – Sequence change class for RNA level</p> <h2>SYNOPSIS</h2>
<pre><code>   $rnachange = Bio::Variation::RNAChange-&gt;new
       ('-start'         =&gt; $start,
        '-end'           =&gt; $end,
        '-length'        =&gt; $len,
        '-codon_pos'     =&gt; $cp,
        '-upStreamSeq'   =&gt; $upflank,
        '-dnStreamSeq'   =&gt; $dnflank,
        '-proof'         =&gt; $proof,
        '-isMutation'    =&gt; 1,
        '-mut_number'    =&gt; $mut_number
       );
   $a1 = Bio::Variation::Allele-&gt;new;
   $a1-&gt;seq('a');
   $rnachange-&gt;allele_ori($a1);
   my $a2 = Bio::Variation::Allele-&gt;new;
   $a2-&gt;seq('t');
   $rnachange-&gt;add_Allele($a2);
   $rnachange-&gt;allele_mut($a2);
   print "The codon change is ", $rnachange-&gt;codon_ori,
       "&gt;", $rnachange-&gt;codon_mut, "\n";
   # add it to a SeqDiff container object
   $seqdiff-&gt;add_Variant($rnachange);
   # and create links to and from DNA level mutation objects
   $rnachange-&gt;DNAMutation($dnamut);
   $dnamut-&gt;RNAChange($rnachange);</code></pre><h2>DESCRIPTION</h2>
<p>The instantiable class Bio::Variation::DNAMutation describes basic sequence changes at RNA molecule level. It uses methods defined in superclass Bio::Variation::VariantI. See Bio::Variation::VariantI for details.</p>
<p>You are normally expected to create a corresponding Bio::Variation::DNAMutation object even if mutation is defined at RNA level. The numbering follows then cDNA numbering. Link the DNAMutation object to the RNAChange object using the method <b>DNAMutation()</b>. If the variation described by a RNAChange object is translated, link the corresponding Bio::Variation::AAChange object to it using method <b>AAChange()</b>. See Bio::Variation::DNAMutation and Bio::Variation::AAChange for more information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>codon_ori</h3>
<pre> Title   : codon_ori
 Usage   : $obj-&gt;codon_ori();
 Function:
            Sets and returns codon_ori triplet.  If value is not set,
            creates the codon triplet from the codon position and
            flanking sequences.  The string has to be three characters
            long. The character content is not checked.
 Example :
 Returns : string
 Args    : string
</pre> <h3>codon_mut</h3>
<pre> Title   : codon_mut
 Usage   : $obj-&gt;codon_mut();
 Function:
            Sets and returns codon_mut triplet.  If value is not
            set, creates the codon triplet from the codon position and
            flanking sequences. Return undef for other than point mutations.
 Example :
 Returns : string
 Args    : string
</pre> <h3>codon_pos</h3>
<pre> Title   : codon_pos
 Usage   : $obj-&gt;codon_pos();
 Function:
            Sets and returns the position of the mutation start in the
            codon. If value is not set, returns false.
 Example :
 Returns : 1,2,3
 Args    : none if get, the new value if set
</pre> <h3>codon_table</h3>
<pre> Title   : codon_table
 Usage   : $obj-&gt;codon_table();
 Function:
            Sets and returns the codon table id of the RNA
            If value is not set, returns 1, 'universal' code, as the default.
 Example :
 Returns : integer
 Args    : none if get, the new value if set
</pre> <h3>DNAMutation</h3>
<pre> Title   : DNAMutation
 Usage   : $mutobj = $obj-&gt;DNAMutation;
         : $mutobj = $obj-&gt;DNAMutation($objref);
 Function: Returns or sets the link-reference to a mutation/change object.
           If there is no link, it will return undef
 Returns : an obj_ref or undef
</pre> <h3>AAChange</h3>
<pre> Title   : AAChange
 Usage   : $mutobj = $obj-&gt;AAChange;
         : $mutobj = $obj-&gt;AAChange($objref);
 Function: Returns or sets the link-reference to a mutation/change object.
           If there is no link, it will return undef
 Returns : an obj_ref or undef
</pre> <h3>exons_modified</h3>
<pre> Title   : exons_modified
 Usage   : $modified = $obj-&gt;exons_modified;
         : $modified = $obj-&gt;exons_modified(1);
 Function: Returns or sets information (example: a simple boolean flag) about
           the modification of exons as a result of a mutation.
</pre> <h3>region</h3>
<pre> Title   : region
 Usage   : $obj-&gt;region();
 Function:
            Sets and returns the name of the sequence region type or
            protein domain at this location.  If value is not set,
            returns false.
 Example :
 Returns : string
 Args    : string
</pre> <h3>cds_end</h3>
<pre> Title   : cds_end
 Usage   : $cds_end = $obj-&gt;get_cds_end();
 Function:
           Sets or returns the cds_end from the beginning of the DNA sequence
           to the coordinate start used to describe variants.
           Should be the location of the last nucleotide of the
           terminator codon of the gene.
 Example :
 Returns : value of cds_end, a scalar
 Args    :
</pre> <h3>label</h3>
<pre> Title   : label
 Usage   : $obj-&gt;label();
 Function:
            Sets and returns mutation event label(s).  If value is not
            set, or no argument is given returns false.  Each
            instantiable subclass of L&lt;Bio::Variation::VariantI&gt; needs
            to implement this method. Valid values are listed in
            'Mutation event controlled vocabulary' in
            http://www.ebi.ac.uk/mutations/recommendations/mutevent.html.
 Example :
 Returns : string
 Args    : string
</pre> <h3>_change_codon_pos</h3>
<pre> Title   : _change_codon_pos
 Usage   : $newCodonPos = _change_codon_pos($myCodonPos, 5)
 Function:
           Keeps track of the codon position in a changeing sequence
 Returns : codon_pos = integer 1, 2 or 3
 Args    : valid codon position
           signed integer offset to a new location in sequence
</pre>
