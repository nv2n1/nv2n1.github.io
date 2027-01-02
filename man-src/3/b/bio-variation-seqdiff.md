---
title: "Bio::Variation::SeqDiff(3)"
name: "bio-variation-seqdiff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-seqdiff/"
description: "Bio::Variation::SeqDiff – Container class for mutation/variant descriptions"
---

<p>Bio::Variation::SeqDiff – Container class for mutation/variant descriptions</p> <h2>SYNOPSIS</h2>
<pre><code>  $seqDiff = Bio::Variation::SeqDiff-&gt;new (
                                           -id =&gt; $M20132,
                                           -alphabet =&gt; 'rna',
                                           -gene_symbol =&gt; 'AR'
                                           -chromosome =&gt; 'X',
                                           -numbering =&gt; 'coding'
                                           );
  # get a DNAMutation object somehow
  $seqDiff-&gt;add_Variant($dnamut);
  print  $seqDiff-&gt;sys_name(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>SeqDiff stores Bio::Variation::VariantI object references and descriptive information common to all changes in a sequence. Mutations are understood to be any kind of sequence markers and are expected to occur in the same chromosome. See Bio::Variation::VariantI for details.</p>
<p>The methods of SeqDiff are geared towards describing mutations in human genes using gene-based coordinate system where 'A' of the initiator codon has number 1 and the one before it -1. This is according to conventions of human genetics.</p>
<p>There will be class Bio::Variation::Genotype to describe markers in different chromosomes and diploid genototypes.</p>
<p>Classes implementing Bio::Variation::VariantI interface are Bio::Variation::DNAMutation, Bio::Variation::RNAChange, and Bio::Variation::AAChange. See Bio::Variation::VariantI, Bio::Variation::DNAMutation, Bio::Variation::RNAChange, and Bio::Variation::AAChange for more information.</p>
<p>Variant objects can be added using two ways: an array passed to the constructor or as individual Variant objects with add_Variant method.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email: heikki-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Eckhard Lehmann, ecky@e-lehmann.de</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre>  Title   : new
  Usage   : $seqDiff = Bio::Variation::SeqDiff-&gt;new;
  Function: generates a new Bio::Variation::SeqDiff
  Returns : reference to a new object of class SeqDiff
  Args    :
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $obj-&gt;id(H0001); $id = $obj-&gt;id();
 Function: 
           Sets or returns the id of the seqDiff.
           Should be used to give the collection of variants a UID
           without semantic associations.
 Example : 
 Returns : value of id, a scalar
 Args    : newvalue (optional)
</pre> <h3>sysname</h3>
<pre> Title   : sysname
 Usage   : $obj-&gt;sysname('5C&gt;G'); $sysname = $obj-&gt;sysname();
 Function: 
           Sets or returns the systematic name of the seqDiff.  The
           name should follow the HUGO Mutation Database Initiative
           approved nomenclature. If called without first setting the
           value, will generate it from L&lt;Bio::Variation::DNAMutation&gt;
           objects attached.
 Example : 
 Returns : value of sysname, a scalar
 Args    : newvalue (optional)
</pre> <h3>trivname</h3>
<pre> Title   : trivname
 Usage   : $obj-&gt;trivname('[A2G;T56G]'); $trivname = $obj-&gt;trivname();
 Function: 
           Sets or returns the trivial name of the seqDiff.
           The name should follow the HUGO Mutation Database Initiative
           approved nomenclature. If called without first setting the
           value, will generate it from L&lt;Bio::Variation::AAChange&gt;
           objects attached.
 Example : 
 Returns : value of trivname, a scalar
 Args    : newvalue (optional)
</pre> <h3>chromosome</h3>
<pre> Title   : chromosome
 Usage   : $obj-&gt;chromosome('X'); $chromosome = $obj-&gt;chromosome();
 Function: 
           Sets or returns the chromosome (&quot;linkage group&quot;) of the seqDiff.
 Example : 
 Returns : value of chromosome, a scalar
 Args    : newvalue (optional)
</pre> <h3>gene_symbol</h3>
<pre> Title   : gene_symbol
 Usage   : $obj-&gt;gene_symbol('FOS'); $gene_symbol = $obj-&gt;gene_symbol;
 Function: 
           Sets or returns the gene symbol for the studied CDS.
 Example : 
 Returns : value of gene_symbol, a scalar
 Args    : newvalue (optional)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description('short description'); $descr = $obj-&gt;description();
 Function: 
           Sets or returns the short description of the seqDiff.
 Example : 
 Returns : value of description, a scalar
 Args    : newvalue (optional)
</pre> <h3>alphabet</h3>
<pre> Title   : alphabet
 Usage   : if( $obj-&gt;alphabet eq 'dna' ) { /Do Something/ }
 Function: Returns the type of primary reference sequence being one of 
           'dna', 'rna' or 'protein'. This is case sensitive.
 Returns : a string either 'dna','rna','protein'. 
 Args    : none
</pre> <h3>numbering</h3>
<pre> Title   : numbering
 Usage   : $obj-&gt;numbering('coding'); $numbering = $obj-&gt;numbering();
 Function: 
           Sets or returns the string giving the numbering schema used
           to describe the variants.
 Example : 
 Returns : value of numbering, a scalar
 Args    : newvalue (optional)
</pre> <h3>offset</h3>
<pre> Title   : offset
 Usage   : $obj-&gt;offset(124); $offset = $obj-&gt;offset();
 Function: 
           Sets or returns the offset from the beginning of the DNA sequence 
           to the coordinate start used to describe variants. Typically
           the beginning of the coding region of the gene. 
           The cds_start should be 1 + offset.
 Example : 
 Returns : value of offset, a scalar
 Args    : newvalue (optional)
</pre> <h3>cds_start</h3>
<pre> Title   : cds_start
 Usage   : $obj-&gt;cds_start(123); $cds_start = $obj-&gt;cds_start();
 Function: 
           Sets or returns the cds_start from the beginning of the DNA
           sequence to the coordinate start used to describe
           variants. Typically the beginning of the coding region of
           the gene. Needs to be and is implemented as 1 + offset.
 Example : 
 Returns : value of cds_start, a scalar
 Args    : newvalue (optional)
</pre> <h3>cds_end</h3>
<pre> Title   : cds_end
 Usage   : $obj-&gt;cds_end(321); $cds_end = $obj-&gt;cds_end();
 Function: 
           Sets or returns the position of the last nucleotitide of the
           termination codon. The coordinate system starts from cds_start.
 Example : 
 Returns : value of cds_end, a scalar
 Args    : newvalue (optional)
</pre> <h3>rna_offset</h3>
<pre> Title   : rna_offset
 Usage   : $obj-&gt;rna_offset(124); $rna_offset = $obj-&gt;rna_offset();
 Function: 
           Sets or returns the rna_offset from the beginning of the RNA sequence 
           to the coordinate start used to describe variants. Typically
           the beginning of the coding region of the gene. 
 Example : 
 Returns : value of rna_offset, a scalar
 Args    : newvalue (optional)
</pre> <h3>rna_id</h3>
<pre> Title   : rna_id
 Usage   : $obj-&gt;rna_id('transcript#3'); $rna_id = $obj-&gt;rna_id();
 Function: 
            Sets or returns the ID for original RNA sequence of the seqDiff.
 Example : 
 Returns : value of rna_id, a scalar
 Args    : newvalue (optional)
</pre> <h3>add_Variant</h3>
<pre> Title   : add_Variant
 Usage   : $obj-&gt;add_Variant($variant)
 Function: 
           Pushes one Bio::Variation::Variant into the list of variants.
           At the same time, creates a link from the Variant to SeqDiff
           using its SeqDiff method.
 Example : 
 Returns : 1 when succeeds, 0 for failure.
 Args    : Variant object
</pre> <h3>each_Variant</h3>
<pre> Title   : each_Variant
 Usage   : $obj-&gt;each_Variant();
 Function: 
            Returns a list of Variants.
 Example : 
 Returns : list of Variants
 Args    : none
</pre> <h3>add_Gene</h3>
<pre> Title   : add_Gene
 Usage   : $obj-&gt;add_Gene($gene)
 Function: 
           Pushes one L&lt;Bio::LiveSeq::Gene&gt; into the list of genes.
 Example : 
 Returns : 1 when succeeds, 0 for failure.
 Args    : Bio::LiveSeq::Gene object
</pre>
<p>See Bio::LiveSeq::Gene for more information.</p> <h3>each_Gene</h3>
<pre> Title   : each_Gene
 Usage   : $obj-&gt;each_Gene();
 Function: 
            Returns a list of L&lt;Bio::LiveSeq::Gene&gt;s.
 Example : 
 Returns : list of Genes
 Args    : none
</pre> <h3>dna_ori</h3>
<pre> Title   : dna_ori
 Usage   : $obj-&gt;dna_ori('atgctgctgctgct'); $dna_ori = $obj-&gt;dna_ori();
 Function: 
            Sets or returns the original DNA sequence string of the seqDiff.
 Example : 
 Returns : value of dna_ori, a scalar
 Args    : newvalue (optional)
</pre> <h3>dna_mut</h3>
<pre> Title   : dna_mut
 Usage   : $obj-&gt;dna_mut('atgctggtgctgct'); $dna_mut = $obj-&gt;dna_mut();
 Function: 
            Sets or returns the mutated DNA sequence of the seqDiff.
            If sequence has not been set generates it from the
            original sequence and DNA mutations.
 Example : 
 Returns : value of dna_mut, a scalar
 Args    : newvalue (optional)
</pre> <h3>rna_ori</h3>
<pre> Title   : rna_ori
 Usage   : $obj-&gt;rna_ori('atgctgctgctgct'); $rna_ori = $obj-&gt;rna_ori();
 Function: 
            Sets or returns the original RNA sequence of the seqDiff.
 Example : 
 Returns : value of rna_ori, a scalar
 Args    : newvalue (optional)
</pre> <h3>rna_mut</h3>
<pre> Title   : rna_mut
 Usage   : $obj-&gt;rna_mut('atgctggtgctgct'); $rna_mut = $obj-&gt;rna_mut();
 Function: 
            Sets or returns the mutated RNA sequence of the seqDiff.
 Example : 
 Returns : value of rna_mut, a scalar
 Args    : newvalue (optional)
</pre> <h3>aa_ori</h3>
<pre> Title   : aa_ori
 Usage   : $obj-&gt;aa_ori('MAGVLL*'); $aa_ori = $obj-&gt;aa_ori();
 Function: 
            Sets or returns the original protein sequence of the seqDiff.
 Example : 
 Returns : value of aa_ori, a scalar
 Args    : newvalue (optional)
</pre> <h3>aa_mut</h3>
<pre> Title   : aa_mut
 Usage   : $obj-&gt;aa_mut('MA*'); $aa_mut = $obj-&gt;aa_mut();
 Function: 
            Sets or returns the mutated protein sequence of the seqDiff.
 Example : 
 Returns : value of aa_mut, a scalar
 Args    : newvalue (optional)
</pre> <h3>seqobj</h3>
<pre> Title   : seqobj
 Usage   : $dnaobj = $obj-&gt;seqobj('dna_mut');
 Function: 
            Returns the any original or mutated sequences as a
            Bio::PrimarySeq object.
 Example : 
 Returns : Bio::PrimarySeq object for the requested sequence
 Args    : string, method name for the sequence requested
</pre>
<p>See Bio::PrimarySeq for more information.</p> <h3>alignment</h3>
<pre> Title   : alignment
 Usage   : $obj-&gt;alignment
 Function: 
           Returns a pretty RNA/AA sequence alignment from linked
           objects.  Under construction: Only simple coding region
           point mutations work.
 Example : 
 Returns : 
 Args    : none
</pre>
