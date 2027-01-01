---
title: "Bio::Tools::Alignment::Trim(3)"
name: "bio-tools-alignment-trim"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-alignment-trim/"
description: "Bio::Tools::Alignment::Trim – A kludge to do specialized trimming of sequence based on quality."
---

<p>Bio::Tools::Alignment::Trim – A kludge to do specialized trimming of 	sequence based on quality.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Alignment::Trim;
  $o_trim = Bio::Tools::Alignment::Trim-&gt;new();
  $o_trim-&gt;set_reverse_designator("R");
  $o_trim-&gt;set_forward_designator("F");</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialized module designed by Chad for Chad to trim sequences based on a highly specialized list of requirements. In other words, write something that will trim sequences 'just like the people in the lab would do manually'.</p>
<p>I settled on a sliding-window-average style of search which is ugly and slow but does _exactly_ what I want it to do.</p>
<p>Mental note: rewrite this.</p>
<p>It is very important to keep in mind the context in which this module was written: strictly to support the projects for which Consed.pm was designed.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists     - About the mailing
lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chad Matsalla</h2>
<p>Email bioinformatics-at-dieselwurks.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>new()</b></h3>
<pre> Title   : new()
 Usage   : $o_trim = Bio::Tools::Alignment::Trim-&gt;new();
 Function: Construct the Bio::Tools::Alignment::Trim object. No parameters
           are required to create this object. It is strictly a bundle of
           functions, as far as I am concerned.
 Returns : A reference to a Bio::Tools::Alignment::Trim object.
 Args    : (optional)
           -windowsize (default 10)
           -phreds (default 20)
</pre> <h3>set_designators($forward_designator,$reverse_designator)</h3>
<pre> Title   : set_designators(&lt;forward&gt;,&lt;reverse&gt;)
 Usage   : $o_trim-&gt;set_designators(&quot;F&quot;,&quot;R&quot;)
 Function: Set the string by which the system determines whether a given
        sequence represents a forward or a reverse read.
 Returns : Nothing.
 Args    : two scalars: one representing the forward designator and one
        representing the reverse designator
</pre> <h3>set_forward_designator($designator)</h3>
<pre> Title   : set_forward_designator($designator)
 Usage   : $o_trim-&gt;set_forward_designator(&quot;F&quot;)
 Function: Set the string by which the system determines if a given
        sequence is a forward read.
 Returns : Nothing.
 Args    : A string representing the forward designator of this project.
</pre> <h3>set_reverse_designator($reverse_designator)</h3>
<pre> Title   : set_reverse_designator($reverse_designator)
 Function: Set the string by which the system determines if a given
        sequence is a reverse read.
 Usage   : $o_trim-&gt;set_reverse_designator(&quot;R&quot;)
 Returns : Nothing.
 Args    : A string representing the forward designator of this project.
</pre> <h3><b>get_designators()</b></h3>
<pre> Title   : get_designators()
 Usage   : $o_trim-&gt;get_designators()
 Returns : A string describing the current designators.
 Args    : None
 Notes   : Really for informational purposes only. Duh.
</pre> <h3><b>trim_leading_polys()</b></h3>
<pre> Title   : trim_leading_polys()
 Usage   : $o_trim-&gt;trim_leading_polys()
 Function: Not implemented. Does nothing.
 Returns : Nothing.
 Args    : None.
 Notes   : This function is not implemented. Part of something I wanted to
        do but never got around to doing.
</pre> <h3><b>dump_hash()</b></h3>
<pre> Title   : dump_hash()
 Usage   : $o_trim-&gt;dump_hash()
 Function: Unimplemented.
 Returns : Nothing.
 Args    : None.
 Notes   : Does nothing.
</pre> <h3>trim_singlet($sequence,$quality,$name,$class)</h3>
<pre> Title   : trim_singlet($sequence,$quality,$name,$class)
 Usage   : ($r_trim_points,$trimmed_sequence) =
        @{$o_trim-&gt;trim_singlet($sequence,$quality,$name,$class)};
 Function: Trim a singlet based on its quality.
 Returns : a reference to an array containing the forward and reverse
        trim points and the trimmed sequence.
 Args    : $sequence : A sequence (SCALAR, please)
           $quality : A _scalar_ of space-delimited quality values.
           $name : the name of the sequence
           $class : The class of the sequence. One of qw(singlet
                singleton doublet pair multiplet)
 Notes   : At the time this was written the bioperl objects SeqWithQuality
        and PrimaryQual did not exist. This is what is with the clumsy
        passing of references and so on. I will rewrite this next time I
        have to work with it. I also wasn't sure whether this function
        should return just the trim points or the points and the sequence.
        I decided that I always wanted both so that's how I implemented
        it.
     - Note that the size of the sliding windows is set during construction of
       the Bio::Tools::Alignment::Trim object.
</pre> <h3>trim_doublet($sequence,$quality,$name,$class)</h3>
<pre> Title   : trim_doublet($sequence,$quality,$name,$class) 
 Usage   : ($r_trim_points,$trimmed_sequence) =
            @{$o_trim-&gt;trim_singlet($sequence,$quality,$name,$class)};
 Function: Trim a singlet based on its quality.
 Returns : a reference to an array containing the forward and reverse
 Args    : $sequence : A sequence
           $quality : A _scalar_ of space-delimited quality values.
           $name : the name of the sequence
           $class : The class of the sequence. One of qw(singlet
                singleton doublet pair multiplet)
 Notes   : At the time this was written the bioperl objects SeqWithQuality
        and PrimaryQual did not exist. This is what is with the clumsy
        passing of references and so on. I will rewrite this next time I
        have to work with it. I also wasn't sure whether this function
        should return just the trim points or the points and the sequence.
        I decided that I always wanted both so that's how I implemented
        it.
</pre> <h3>chop_sequence($name,$class,$sequence,@points)</h3>
<pre> Title   : chop_sequence($name,$class,$sequence,@points)
 Usage   : ($start_point,$end_point,$chopped_sequence) = 
        $o_trim-&gt;chop_sequence($name,$class,$sequence,@points);
 Function: Chop a sequence based on its name, class, and sequence.
 Returns : an array containing three scalars:
        1- the start trim point
        2- the end trim point
        3- the chopped sequence
 Args    :
           $name : the name of the sequence
           $class : The class of the sequence. One of qw(singlet
                singleton doublet pair multiplet)
           $sequence : A sequence
           @points : An array containing two elements- the first contains
                the start trim point and the second conatines the end trim
                point.
</pre> <h3>_get_start($r_quals,$windowsize,$phreds,$offset)</h3>
<pre> Title   : _get_start($r_quals,$windowsize,$phreds,$offset)
 Usage   : $start_base = $self-&gt;_get_start($r_windows,5,20);
 Function: Provide the start trim point for this sequence.
 Returns : a scalar representing the start of the sequence
 Args    : 
        $r_quals : A reference to an array containing quality values. In
                context, this array of values has been smoothed by then
                sliding window-look ahead algorithm.
        $windowsize : The size of the window used when the sliding window
                look-ahead average was calculated.
        $phreds : &lt;fill in what this does here&gt;
        $offset : &lt;fill in what this does here&gt;
</pre> <h3>_get_end($r_qual,$windowsize,$phreds,$count)</h3>
<pre> Title   : _get_end($r_qual,$windowsize,$phreds,$count)
 Usage   : my $end_base = &amp;_get_end($r_windows,20,20,$start_base);
 Function: Get the end trim point for this sequence.
 Returns : A scalar representing the end trim point for this sequence.
 Args    : 
        $r_qual : A reference to an array containing quality values. In
                context, this array of values has been smoothed by then
                sliding window-look ahead algorithm.
        $windowsize : The size of the window used when the sliding window
                look-ahead average was calculated.
        $phreds : &lt;fill in what this does here&gt;
        $count : Start looking for the end of the sequence here.
</pre> <h3>count_doublet_trailing_zeros($r_qual)</h3>
<pre> Title   : count_doublet_trailing_zeros($r_qual)
 Usage   : my $start_of_trailing_zeros = &amp;count_doublet_trailing_zeros(\@qual);
 Function: Find out when the trailing zero qualities start.
 Returns : A scalar representing where the zeros start.
 Args    : A reference to an array of quality values.
 Notes   : Again, this should be rewritten to use PrimaryQual objects.
        A more detailed explanation of why phrap puts these zeros here should
        be written and placed here. Please email and hassle the author.
</pre> <h3>_sliding_window($r_quals,$windowsize)</h3>
<pre> Title   : _sliding_window($r_quals,$windowsize)
 Usage   : my $r_windows = &amp;_sliding_window(\@qual,$windowsize);
 Function: Create a sliding window, look-forward-average on an array
        of quality values. Used to smooth out differences in qualities.
 Returns : A reference to an array containing the smoothed values.
 Args    : $r_quals: A reference to an array containing quality values.
           $windowsize : The size of the sliding window.
 Notes   : This was written before PrimaryQual objects existed. They
           should use that object but I haven't rewritten this yet.
</pre> <h3>_print_formatted_qualities</h3>
<pre> Title   : _print_formatted_qualities(\@quals)
 Usage   : &amp;_print_formatted_qualities(\@quals);
 Returns : Nothing. Prints.
 Args    : A reference to an array containing quality values.
 Notes   : An internal procedure used in debugging. Prints out an array nicely.
</pre> <h3>_get_end_old($r_qual,$windowsize,$phreds,$count)</h3>
<pre> Title   : _get_end_old($r_qual,$windowsize,$phreds,$count)
 Usage   : Deprecated. Don't use this!
 Returns : Deprecated. Don't use this!
 Args    : Deprecated. Don't use this!
</pre>
