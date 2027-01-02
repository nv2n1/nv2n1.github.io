---
title: "TFBS::Site(3)"
name: "tfbs-site"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-site/"
description: "TFBS::Site – a nucleotide sequence feature object representing (possibly putative) transcription factor binding site."
---

<p>TFBS::Site – a nucleotide sequence feature object representing (possibly putative) transcription factor binding site.</p> <h2>SYNOPSIS</h2>
<pre><code>    # manual creation of site object;
    # for details, see documentation of Bio::SeqFeature::Generic;
    my $site = TFBS::Site
                  (-start =&gt; $start_pos,     # integer
                   -end   =&gt; $end_pos,       # integer
                   -score =&gt; $score,         # float
                   -source =&gt; "TFBS",        # string
                   -primary =&gt; "TF binding site",  # primary tag
                   -strand =&gt; $strand,       # -1, 0 or 1
                   -seqobj =&gt; $seqobj,       # a Bio::Seq object whose sequence
                                             #            contains the site
                   -pattern =&gt; $pattern_obj  # usu. TFBS::Matrix:PWM obj.
                   -);
    # Searching sequence with a pattern (PWM) and retrieving individual sites:
    #
    #   The following objects should be defined for this example:
    #       $pwm    -   a TFBS::Matrix::PWM object
    #       $seqobj -   a Bio::Seq object
    #   Consult the documentation for the above modules if you do not know
    #   how to create them.
    #   Scanning sequence with $pwm returns a TFBS::SiteSet object:
    my $site_set = $pwm-&gt;search_seq(-seqobj =&gt; $seqobj,
                                    -threshold =&gt; "80%");
    #   To retrieve individual sites from $site_set, create an iterator obj:
    my $site_iterator = $site_set-&gt;Iterator(-sort_by =&gt; "score");
    while (my $site = $site_iterator-&gt;next())  {
        # do something with $site
    }</code></pre><h2>DESCRIPTION</h2>
<p>TFBS::Site object holds data for a (possibly predicted) transcription factor binding site on a nucleotide sequence (start, end, strand, score, tags, as well as references to the corresponding sequence and pattern objects). TFBS::Site is a subclass of Bio::SeqFeature::Generic and has access to all of its method. Additionally, it contains the <b>pattern()</b> method, an accessor for pattern object associated with the site object.</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p>
<p>TFBS::Site is a class that extends Bio::SeqFeature::Generic. Please consult Bio::SeqFeature::Generic documentation for other available methods.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $site = TFBS::Site-&gt;new(%args)
 Function: constructor for the TFBS::Site object
 Returns : TFBS::Site object
 Args    : -start,       # integer
           -end,         # integer
           -strand,      # -1, 0 or 1
           -score,       # float
           -source,      # string (method used to detect it)
           -primary,     # string (primary tag)
           -seqobj,      # a Bio::Seq object
           -pattern      # a pattern object, usu. TFBS::Matrix::PWM
</pre> <h3>pattern</h3>
<pre> Title   : pattern
 Usage   : my $pattern = $site-&gt;pattern();  # gets the pattern
           $site-&gt;pattern($pwm);            # sets the pattern to $pwm
 Function: gets/sets the pattern object associated with the site
 Returns : pattern object, here TFBS::Matrix::PWM object
 Args    : pattern object (optional, for setting the pattern only)
</pre> <h3>rel_score</h3>
<pre> Title   : rel_score
 Usage   : my $percent_score = $site-&gt;rel_score() * 100;  # gets the pattern
 Function: gets relative score (between 0.0 to 1.0) with respect of the score
           range of the associated pattern (matrix)
 Returns : floating point number between 0 and 1,
           or undef if pattern not defined
 Args    : none
</pre> <h3>GFF</h3>
<pre> Title   : GFF
 Usage   : print $site-&gt;GFF();
         : print $site-&gt;GFF($gff_formatter)
 Function: returns a &quot;standard&quot; GFF string - the &quot;generic&quot; gff_string
           method is left untouched for possible customizations
 Returns : a string (NOT newline terminated! )
 Args    : a $gff_formatter function reference (optional)
</pre> <h3>location</h3> <h3>start</h3> <h3>end</h3> <h3>length</h3> <h3>score</h3> <h3>frame</h3> <h3>sub_SeqFeature</h3> <h3>add_sub_SeqFeature</h3> <h3>flush_sub_SeqFeature</h3> <h3>primary_tag</h3> <h3>source_tag</h3> <h3>has_tag</h3> <h3>add_tag_value</h3> <h3>each_tag_value</h3> <h3>all_tags</h3> <h3>remove_tag</h3> <h3>attach_seq</h3> <h3>seq</h3> <h3>entire_seq</h3> <h3>seq_id</h3> <h3>annotation</h3> <h3>gff_format</h3> <h3>gff_string</h3>
<p>The above methods are inherited from Bio::SeqFeature::Generic. Please see Bio::SeqFeature::Generic for details on their usage.</p>
