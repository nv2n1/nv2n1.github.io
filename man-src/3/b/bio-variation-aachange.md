---
title: "Bio::Variation::AAChange(3)"
name: "bio-variation-aachange"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-aachange/"
description: "Bio::Variation::AAChange – Sequence change class for polypeptides"
---

<p>Bio::Variation::AAChange – Sequence change class for polypeptides</p> <h2>SYNOPSIS</h2>
<pre><code>   $aamut = Bio::Variation::AAChange-&gt;new
       ('-start'         =&gt; $start,
        '-end'           =&gt; $end,
        '-length'        =&gt; $len,
        '-proof'         =&gt; $proof,
        '-isMutation'    =&gt; 1,
        '-mut_number'    =&gt; $mut_number
        );
   my $a1 = Bio::Variation::Allele-&gt;new;
   $a1-&gt;seq($ori) if $ori;
   $aamut-&gt;allele_ori($a1);
   my $a2 = Bio::Variation::Allele-&gt;new;
   $a2-&gt;seq($mut) if $mut;
   $aachange-&gt;add_Allele($a2);
   $aachange-&gt;allele_mut($a2);
   print  "\n";
   # add it to a SeqDiff container object
   $seqdiff-&gt;add_Variant($rnachange);
   # and create links to and from RNA level variant objects
   $aamut-&gt;RNAChange($rnachange);
   $rnachange-&gt;AAChange($rnachange);</code></pre><h2>DESCRIPTION</h2>
<p>The instantiable class Bio::Variation::RNAChange describes basic sequence changes at polypeptide level. It uses methods defined in superclass Bio::Variation::VariantI, see Bio::Variation::VariantI for details.</p>
<p>If the variation described by a AAChange object has a known Bio::Variation::RNAAChange object, create the link with method <b>AAChange()</b>. See Bio::Variation::AAChange for more information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>RNAChange</h3>
<pre> Title   : RNAChange
 Usage   : $mutobj = $self-&gt;RNAChange;
         : $mutobj = $self-&gt;RNAChange($objref);
 Function: Returns or sets the link-reference to a mutation/change object.
           If there is no link, it will return undef
 Returns : an obj_ref or undef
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
</pre> <h3>similarity_score</h3>
<pre> Title   : similarity_score
 Usage   : $self-&gt;similarity_score
 Function: Measure for evolutionary conservativeness
           of single amino substitutions. Uses BLOSUM62.
           Negative numbers are noncoservative changes.
 Returns : integer, undef if not single amino acid change
</pre> <h3>trivname</h3>
<pre> Title   : trivname
 Usage   : $self-&gt;trivname
 Function: 
           Given a Bio::Variation::AAChange object with linked
           Bio::Variation::RNAChange and Bio::Variation::DNAMutation
           objects, this subroutine creates a string corresponding to
           the 'trivial name' of the mutation. Trivial name is
           specified in Antonorakis &amp; MDI Nomenclature Working Group:
           Human Mutation 11:1-3, 1998.
 Returns : string
</pre>
