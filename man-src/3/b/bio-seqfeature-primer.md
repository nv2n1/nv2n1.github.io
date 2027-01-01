---
title: "Bio::SeqFeature::Primer(3)"
name: "bio-seqfeature-primer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-primer/"
description: "Bio::SeqFeature::Primer – Primer Generic SeqFeature"
---

<p>Bio::SeqFeature::Primer – Primer Generic SeqFeature</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::SeqFeature::Primer;
  # Primer object with explicitly-defined sequence object or sequence string
  my $primer = Bio::SeqFeature::Primer-&gt;new( -seq =&gt; 'ACGTAGCT' );
  $primer-&gt;display_name('test_id');
  print "These are the details of the primer:\n".
        "Name:     ".$primer-&gt;display_name."\n".  
        "Tag:      ".$primer-&gt;primary_tag."\n".   # always 'Primer'
        "Sequence: ".$primer-&gt;seq-&gt;seq."\n".
        "Tm:       ".$primer-&gt;Tm."\n\n";            # melting temperature
  # Primer object with implicit sequence object
  # It is a lighter approach for when the primer location on a template is known
  use Bio::Seq;
  my $template = Bio::Seq-&gt;new( -seq =&gt; 'ACGTAGCTCTTTTCATTCTGACTGCAACG' );
  $primer   = Bio::SeqFeature::Primer-&gt;new( -start =&gt; 1, -end =&gt;5, -strand =&gt; 1 );
  $template-&gt;add_SeqFeature($primer);
  print "Primer sequence is: ".$primer-&gt;seq-&gt;seq."\n";
  # Primer sequence is 'ACGTA'</code></pre><h2>DESCRIPTION</h2>
<p>This module handles PCR primer sequences. The Bio::SeqFeature::Primer object is a Bio::SeqFeature::Subseq object that can additionally contain a primer sequence and its coordinates on a template sequence. The <b>primary_tag()</b> for this object is 'Primer'. A method is provided to calculate the melting temperature Tm of the primer. Bio::SeqFeature::Primer objects are useful to build Bio::Seq::PrimedSeq amplicon objects such as the ones returned by Bio::Tools::Primer3.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Rob Edwards, redwards@utmem.edu</p>
<p>The original concept and much of the code was written by Chad Matsalla, bioinformatics1@dieselwurks.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>new()</b></h3>
<pre> Title   : new()
 Usage   : my $primer = Bio::SeqFeature::Primer( -seq =&gt; $seq_object );
 Function: Instantiate a new Bio::SeqFeature::Primer object
 Returns : A Bio::SeqFeature::Primer object
 Args    : -seq , a sequence object or a sequence string (optional)
           -id  , the ID to give to the primer sequence, not feature (optional)
</pre> <h3><b>Tm()</b></h3>
<pre> Title   : Tm()
 Usage   : my $tm = $primer-&gt;Tm(-salt =&gt; 0.05, -oligo =&gt; 0.0000001);
 Function: Calculate the Tm (melting temperature) of the primer
 Returns : A scalar containing the Tm.
 Args    : -salt  : set the Na+ concentration on which to base the calculation
                    (default=0.05 molar).
         : -oligo : set the oligo concentration on which to base the
                    calculation (default=0.00000025 molar).
 Notes   : Calculation of Tm as per Allawi et. al Biochemistry 1997
           36:10581-10594. Also see documentation at
           http://www.idtdna.com/Scitools/Scitools.aspx as they use this
           formula and have a couple nice help pages. These Tm values will be
           about are about 0.5-3 degrees off from those of the idtdna web tool.
           I don't know why.
           This was suggested by Barry Moore (thanks!). See the discussion on
           the bioperl-l with the subject &quot;Bio::SeqFeature::Primer Calculating
           the PrimerTM&quot;
</pre> <h3>Tm_estimate</h3>
<pre> Title   : Tm_estimate
 Usage   : my $tm = $primer-&gt;Tm_estimate(-salt =&gt; 0.05);
 Function: Estimate the Tm (melting temperature) of the primer
 Returns : A scalar containing the Tm.
 Args    : -salt set the Na+ concentration on which to base the calculation.
 Notes   : This is only an estimate of the Tm that is kept in for comparative
           reasons. You should probably use Tm instead!
           This Tm calculations are taken from the Primer3 docs: They are
           based on Bolton and McCarthy, PNAS 84:1390 (1962) 
           as presented in Sambrook, Fritsch and Maniatis,
           Molecular Cloning, p 11.46 (1989, CSHL Press).
           Tm = 81.5 + 16.6(log10([Na+])) + .41*(%GC) - 600/length
           where [Na+] is the molar sodium concentration, %GC is the
           %G+C of the sequence, and length is the length of the sequence.
           However.... I can never get this calculation to give me the same result
           as primer3 does. Don't ask why, I never figured it out. But I did 
           want to include a Tm calculation here because I use these modules for 
           other things besides reading primer3 output.
           The primer3 calculation is saved as 'PRIMER_LEFT_TM' or 'PRIMER_RIGHT_TM'
           and this calculation is saved as $primer-&gt;Tm so you can get both and
           average them!
</pre> <h3>primary_tag, source_tag, location, start, end, strand...</h3>
<p>The documentation of Bio::SeqFeature::Generic describes all the methods that Bio::SeqFeature::Primer object inherit.</p>
