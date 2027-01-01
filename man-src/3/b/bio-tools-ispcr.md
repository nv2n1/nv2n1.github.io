---
title: "Bio::Tools::isPcr(3)"
name: "bio-tools-ispcr"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-ispcr/"
description: "Bio::Tools::isPcr – Parse isPcr output and make features"
---

<p>Bio::Tools::isPcr – Parse isPcr output and make features</p> <h2>SYNOPSIS</h2>
<pre><code>    # A simple annotation pipeline wrapper for isPcr data
    # assuming isPcr data is already generated in file seq1.isPcr
    # and sequence data is in fasta format in file called seq1.fa
    # Note: this parser is meant for the default fasta output from
    # isPcr.  bed and psl output formats are not supported.
    use Bio::Tools::IsPcr;
    use Bio::SeqIO;
    my $parser = Bio::Tools::isPcr-&gt;new(-file =&gt; 'seq1.isPcr');
    my $seqio = Bio::SeqIO-&gt;new(-format =&gt; 'fasta', -file =&gt; 'seq1.fa');
    my $seq = $seqio-&gt;next_seq || die("cannot get a seq object from SeqIO");
    while( my $feat = $parser-&gt;next_feature ) {
        # add isPcr annotation to a sequence
        $seq-&gt;add_SeqFeature($feat);
    }
    my $seqout = Bio::SeqIO-&gt;new(-format =&gt; 'embl');
    $seqout-&gt;write_seq($seq);</code></pre><h2>DESCRIPTION</h2>
<p>This object serves as a parser for isPcr data (in the default fasta format), creating a Bio::SeqFeatureI for each isPcr hit. These can be processed or added as annotation to an existing Bio::SeqI object for the purposes of automated annotation.</p>
<p>This module is adapted from the Bio::Tools::EPCR module written by Jason Stajich (jason-at-bioperl.org).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sheldon McKay</h2>
<p>Email mckays@cshl.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $ispcr = Bio::Tools::isPcr-&gt;new( -file =&gt; $file,
                                              -primary =&gt; $fprimary, 
                                              -source =&gt; $fsource,
                                              -groupclass =&gt; $fgroupclass);
 Function: Initializes a new isPcr parser
 Returns : Bio::Tools::isPcr
 Args    : -fh   =&gt; filehandle
           OR
           -file =&gt; filename
           -primary =&gt; a string to be used as the common value for
                       each features '-primary' tag.  Defaults to
                       the sequence ontology term 'PCR_product'.  
                       (This in turn maps to the GFF 'type'
                       tag (aka 'method')).
            -source =&gt; a string to be used as the common value for
                       each features '-source' tag.  Defaults to
                       'isPcr'. (This in turn maps to the GFF 'source'
                       tag)
            -groupclass =&gt; a string to be used as the name of the tag
                           which will hold the sts marker namefirst
                           attribute.  Defaults to 'name'.
</pre> <h3>next_feature</h3>
<pre> Title   : next_feature
 Usage   : $seqfeature = $obj-&gt;next_feature();
 Function: Returns the next feature available in the analysis result, or
           undef if there are no more features.
 Example :
 Returns : A Bio::SeqFeatureI implementing object, or undef if there are no
           more features.
 Args    : none
</pre> <h3>source</h3>
<pre> Title   : source
 Usage   : $obj-&gt;source($newval)
 Function: 
 Example : 
 Returns : value of source (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>primary</h3>
<pre> Title   : primary
 Usage   : $obj-&gt;primary($newval)
 Function: 
 Example : 
 Returns : value of primary (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>groupclass</h3>
<pre> Title   : groupclass
 Usage   : $obj-&gt;groupclass($newval)
 Function: 
 Example : 
 Returns : value of groupclass (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
