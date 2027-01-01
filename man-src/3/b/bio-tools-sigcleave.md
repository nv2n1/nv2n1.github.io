---
title: "Bio::Tools::Sigcleave(3)"
name: "bio-tools-sigcleave"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-sigcleave/"
description: "Bio::Tools::Sigcleave – Bioperl object for sigcleave analysis"
---

<p>Bio::Tools::Sigcleave – Bioperl object for sigcleave analysis</p> <h2>SYNOPSIS</h2>
<h3>Object Creation</h3><pre><code>  use Bio::Tools::Sigcleave ();
  # to keep the module backwar compatible, you can pass it a sequence string, but
  # there recommended say is to pass it a Seq object
  # this works
  $seq = "MVLLLILSVLLLKEDVRGSAQSSERRVVAHMPGDIIIGALFSVHHQPTVDKVHERKCGAVREQYGI";
  $sig = Bio::Tools::Sigcleave-&gt;new(-seq  =&gt; $seq,
                                                -type =&gt; 'protein',
                                                -threshold=&gt;'3.5',
                                                );
  # but you do:
  $seqobj = Bio::PrimarySeq-&gt;new(-seq =&gt; $seq);
  $sig = Bio::Tools::Sigcleave-&gt;new(-seq  =&gt; $seqobj,
                                                -threshold=&gt;'3.5',
                                                );
  # now you can detect procaryotic signal sequences as well as eucaryotic
  $sig-&gt;matrix('eucaryotic'); # or 'procaryotic'</code></pre><h3>Object Methods &amp; Accessors</h3><pre><code>  # you can use this method to fine tune the threshod before printing out the results
  $sig-&gt;result_count:
  %raw_results      = $sig-&gt;signals;
  $formatted_output = $sig-&gt;pretty_print;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sigcleave&quot; was a program distributed as part of the free EGCG add-on to earlier versions of the GCG Sequence Analysis package. A new implementation of the algorithm is now part of EMBOSS package.</p>
<p>From the EGCG documentation:</p>

<pre>  SigCleave uses the von Heijne method to locate signal sequences, and
  to identify the cleavage site. The method is 95% accurate in
  resolving signal sequences from non-signal sequences with a cutoff
  score of 3.5, and 75-80% accurate in identifying the cleavage
  site. The program reports all hits above a minimum value.
</pre>
<p>The EGCG Sigcleave program was written by Peter Rice (E-mail: pmr@sanger.ac.uk Post: Informatics Division, The Sanger Centre, Wellcome Trust Genome Campus, Hinxton, Cambs, CB10 1SA, UK).</p>
<p>Since EGCG is no longer distributed for the latest versions of GCG, this code was developed to emulate the output of the original program as much as possible for those who lost access to sigcleave when upgrading to newer versions of GCG.</p>
<p>There are 2 accessor methods for this object. &quot;signals&quot; will return a perl associative array containing the sigcleave scores keyed by amino acid position. &quot;pretty_print&quot; returns a formatted string similar to the output of the original sigcleave utility.</p>
<p>In both cases, the &quot;threshold&quot; setting controls the score reporting level. If no value for threshold is passed in by the user, the code defaults to a reporting value of 3.5.</p>
<p>In this implementation the accessor will never return any score/position pair which does not meet the threshold limit. This is the slightly different from the behaviour of the 8.1 EGCG sigcleave program which will report the highest of the under-threshold results if nothing else is found.</p>
<p>Example of pretty_print output:</p>

<pre>        SIGCLEAVE of sigtest from: 1 to 146
        Report scores over 3.5
        Maximum score 4.9 at residue 131
         Sequence:  FVILAAMSIQGSA-NLQTQWKSTASLALET
                    | (signal)    | (mature peptide)
                118            131
         Other entries above 3.5
        Maximum score 3.7 at residue 112
         Sequence:  CSRQLFGWLFCKV-HPGAIVFVILAAMSIQGSANLQTQWKSTASLALET
                   | (signal)    | (mature peptide)
                99            112
</pre> <h2>FEEDBACK</h2>
<p>When updating and maintaining a module, it helps to know that people are actually using it. Let us know if you find a bug, think this code is useful or have any improvements/features to suggest.</p> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Chris Dagdigian, dag-at-sonsorol.org &amp; others</p> <h2>CONTRIBUTORS</h2>
<p>Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>VERSION</h2>
<p>Bio::Tools::Sigcleave, $Id$</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999 Chris Dagdigian &amp; others. All Rights Reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES / SEE ALSO</h2>
<p>von Heijne G. (1986) &quot;A new method for predicting signal sequences cleavage sites.&quot; Nucleic Acids Res. 14, 4683-4690.</p>
<p>von Heijne G. (1987) in &quot;Sequence Analysis in Molecular Biology: Treasure Trove or Trivial Pursuit&quot; (Acad. Press, (1987), 113-117).</p> <h2>APPENDIX</h2>
<p>The following documentation describes the various functions contained in this module. Some functions are for internal use and are not meant to be called by the user; they are preceded by an underscore (&quot;_&quot;).</p> <h2>threshold</h2>
<pre> Title     : threshold
 Usage     : $value = $self-&gt;threshold
 Purpose   : Read/write method sigcleave score reporting threshold.
 Returns   : float.
 Argument  : new value, float
 Throws    : on non-number argument
 Comments  : defaults to 3.5
 See Also   : n/a
</pre> <h2>matrix</h2>
<pre> Title     : matrix
 Usage     : $value = $self-&gt;matrix('procaryotic')
 Purpose   : Read/write method sigcleave matrix.
 Returns   : float.
 Argument  : new value: 'eucaryotic' or 'procaryotic'
 Throws    : on non-number argument
 Comments  : defaults to 3.5
 See Also   : n/a
</pre> <h2>seq</h2>
<pre> Title     : seq
 Usage     : $value = $self-&gt;seq($seq_object)
 Purpose   : set the Seq object to be used
 Returns   : Seq object
 Argument  : protein sequence or Seq object
 See Also   : n/a
</pre> <h2>_Analyze</h2>
<pre> Title     : _Analyze
 Usage     : N/A This is an internal method. Not meant to be called from outside
           : the package
           :
 Purpose   : calculates sigcleave score and amino acid position for the
           : given protein sequence. The score reporting threshold can
           : be adjusted by passing in the &quot;threshold&quot; parameter during
           : object construction. If no threshold is passed in, the code
           : defaults to reporting any scores equal to or above 3.5
           :
 Returns   : nothing. results are added to the object
 Argument  : none.
 Throws    : nothing.
 Comments  : nothing.
See Also   : n/a
</pre> <h2>signals</h2>
<pre> Title     : signals
 Usage     : %sigcleave_results = $sig-&gt;signals;
           :
 Purpose   : Accessor method for sigcleave results
           : 
 Returns   : Associative array. The key value represents the amino acid position
           : and the value represents the score. Only scores that
           : are greater than or equal to the THRESHOLD value are reported.
           : 
 Argument  : none.
 Throws    : none.
 Comments  : none.
See Also   : THRESHOLD
</pre> <h2>result_count</h2>
<pre> Title     : result_count
 Usage     : $count = $sig-&gt;result_count;
           :
 Purpose   : Accessor method for sigcleave results
           : 
 Returns   : Integer, number of results above the threshold
           : 
 Argument  : none.
 Throws    : none.
 Comments  : none.
</pre>
<p>See Also : THRESHOLD</p> <h2>pretty_print</h2>
<pre> Title     : pretty_print
 Usage     : $output = $sig-&gt;pretty_print;
           : print $sig-&gt;pretty_print;
           :
 Purpose   : Emulates the output of the EGCG Sigcleave
           : utility.
           : 
 Returns   : A formatted string.
 Argument  : none.
 Throws    : none.
 Comments  : none.
See Also   : n/a
</pre>
