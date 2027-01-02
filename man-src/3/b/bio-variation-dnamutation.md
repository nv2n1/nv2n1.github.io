---
title: "Bio::Variation::DNAMutation(3)"
name: "bio-variation-dnamutation"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-dnamutation/"
description: "Bio::Variation::DNAMutation – DNA level mutation class"
---

<p>Bio::Variation::DNAMutation – DNA level mutation class</p> <h2>SYNOPSIS</h2>
<pre><code>    $dnamut = Bio::Variation::DNAMutation-&gt;new
        ('-start'         =&gt; $start,
         '-end'           =&gt; $end,
         '-length'        =&gt; $len,
         '-upStreamSeq'   =&gt; $upflank,
         '-dnStreamSeq'   =&gt; $dnflank,
         '-proof'         =&gt; $proof,
         '-isMutation'    =&gt; 1,
         '-mut_number'    =&gt; $mut_number
        );
    $a1 = Bio::Variation::Allele-&gt;new;
    $a1-&gt;seq('a');
    $dnamut-&gt;allele_ori($a1);
    my $a2 = Bio::Variation::Allele-&gt;new;
    $a2-&gt;seq('t');
    $dnamut-&gt;add_Allele($a2);
    print "Restriction changes are ", $dnamut-&gt;restriction_changes, "\n";
    # add it to a SeqDiff container object
    $seqdiff-&gt;add_Variant($dnamut);</code></pre><h2>DESCRIPTION</h2>
<p>The instantiable class Bio::Variation::DNAMutation describes basic sequence changes in genomic DNA level. It uses methods defined in superclass Bio::Variation::VariantI. See Bio::Variation::VariantI for details.</p>
<p>If the variation described by a DNAMutation object is transcibed, link the corresponding Bio::Variation::RNAChange object to it using method <b>RNAChange()</b>. See Bio::Variation::RNAChange for more information.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>CpG</h3>
<pre> Title   : CpG
 Usage   : $obj-&gt;CpG()
 Function: sets and returns boolean values for variation
           hitting a CpG site.  Unset value return -1.
 Example : $obj-&gt;CpG()
 Returns : boolean
 Args    : optional true of false value
</pre> <h3>RNAChange</h3>
<pre> Title   : RNAChange
 Usage   : $mutobj = $obj-&gt;RNAChange;
         : $mutobj = $obj-&gt;RNAChange($objref);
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
</pre> <h3>sysname</h3>
<pre> Title   : sysname
 Usage   : $self-&gt;sysname
 Function:
           This subroutine creates a string corresponding to the
           'systematic name' of the mutation. Systematic name is
           specified in Antonorakis &amp; MDI Nomenclature Working Group:
           Human Mutation 11:1-3, 1998.
 Returns : string
</pre>
