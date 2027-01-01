---
title: "Bio::Seq::Quality(3)"
name: "bio-seq-quality"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-quality/"
description: "Bio::Seq::Quality – Implementation of sequence with residue quality and trace values"
---

<p>Bio::Seq::Quality – Implementation of sequence with residue quality <br/> and trace values</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Seq::Quality;
  # input can be space delimited string or array ref
  my $qual = '0 1 2 3 4 5 6 7 8 9 11 12';
  my $trace = '0 5 10 15 20 25 30 35 40 45 50 55';
  my $seq = Bio::Seq::Quality-&gt;new
      ( -qual =&gt; $qual,
        -trace_indices =&gt; $trace,
        -seq =&gt;  'atcgatcgatcg',
        -id  =&gt; 'human_id',
        -accession_number =&gt; 'S000012',
        -verbose =&gt; -1   # to silence deprecated methods
  );
  my $quals = $seq-&gt;qual; # array ref
  my $traces = $seq-&gt;trace;  # array ref
  my $quals = $seq-&gt;qual_text; # string
  my $traces = $seq-&gt;trace_text; # string
  # get sub values
  $quals = $seq-&gt;subqual(2, 3);  # array ref
  $traces = $seq-&gt;subtrace(2, 3); # array ref
  $quals = $seq-&gt;subqual_text(2, 3); # string
  $quals = $seq-&gt;subtrace_text(2, 3); # string
  # set sub values 
  $seq-&gt;subqual(2, 3, "9 9");
  $seq-&gt;subtrace(2, 3, "9 9");</code></pre><h2>DESCRIPTION</h2>
<p>This object stores base quality values together with the sequence string.</p>
<p>The implementation is based on Bio::Seq::Meta::Array. <b>qual()</b> and <b>trace()</b> are base methods to store and retrieve information that have extensions to retrieve values as a scalar (e.g. <b>qual_text()</b> ), or get or set subvalues (e.g. <b>subqual()</b> ). See Bio::Seq::MetaI for more details.</p>
<p>All the functional code is in Bio::Seq::Meta::Array.</p>
<p>There deprecated methods that are included for compatibility with Bio::Seq::SeqWithQuality. These will print a warning unless verbosity of the object is set to be less than zero.</p> <h2>SEE ALSO</h2>
<p>Bio::Seq::MetaI, Bio::Seq::Meta::Array</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Chad Matsalla, bioinformatics at dieselwurks dot com</p>
<p>Dan Bolser, dan dot bolser at gmail dot com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $metaseq = Bio::Seq::Quality-&gt;new
                ( -qual =&gt; '0 1 2 3 4 5 6 7 8 9 11 12',
                  -trace =&gt; '0 5 10 15 20 25 30 35 40 45 50 55',
                  -seq =&gt;  'atcgatcgatcg',
                  -id  =&gt; 'human_id',
                  -accession_number =&gt; 'S000012',
                );
 Function: Constructor for Bio::Seq::Quality class.  Note that you can
           provide an empty quality and trace strings.
 Returns : a new Bio::Seq::Quality object
</pre> <h3>qual</h3>
<pre> Title   : qual
 Usage   : $qual_values  = $obj-&gt;qual($values_string);
 Function:
           Get and set method for the meta data starting from residue
           position one. Since it is dependent on the length of the
           sequence, it needs to be manipulated after the sequence.
           The length of the returned value always matches the length
           of the sequence.
 Returns : reference to an array of meta data
 Args    : new value, string or array ref or Bio::Seq::PrimaryQual, optional
</pre>
<p>Setting quality values resets the clear range.</p> <h3>qual_text</h3>
<pre> Title   : qual_text
 Usage   : $qual_values  = $obj-&gt;qual_text($values_arrayref);
 Function: Variant of meta() and qual()  guarantied to return a string
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>subqual</h3>
<pre> Title   : subqual
 Usage   : $subset_of_qual_values = $obj-&gt;subqual(10, 20, $value_string);
           $subset_of_qual_values = $obj-&gt;subqual(10, undef, $value_string);
 Function:
           Get and set method for meta data for subsequences.
           Numbering starts from 1 and the number is inclusive, ie 1-2
           are the first two residue of the sequence. Start cannot be
           larger than end but can be equal.
           If the second argument is missing the returned values
           should extend to the end of the sequence.
 Returns : A reference to an array
 Args    : integer, start position
           integer, end position, optional when a third argument present
           new value, optional
</pre> <h3>subqual_text</h3>
<pre> Title   : subqual_text
 Usage   : $meta_values  = $obj-&gt;subqual_text(20, $value_string);
 Function: Variant of subqual() returning a stringified
           representation  of meta data. For details, see L&lt;Bio::Seq::MetaI&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>quality_length</h3>
<pre> Title   : quality_length()
 Usage   : $qual_len  = $obj-&gt;quality_length();
 Function: return the number of elements in the quality array
 Returns : integer
 Args    : -
</pre> <h3>quality_is_flush</h3>
<pre> Title   : quality_is_flush
 Usage   : $quality_is_flush  = $obj-&gt;quality_is_flush()
 Function: Boolean to tell if the trace length equals the sequence length.
           Returns true if force_flush() is set.
 Returns : boolean 1 or 0
 Args    : none
</pre> <h3>trace</h3>
<pre> Title   : trace
 Usage   : $trace_values  = $obj-&gt;trace($values_string);
 Function:
           Get and set method for the meta data starting from residue
           position one. Since it is dependent on the length of the
           sequence, it needs to be manipulated after the sequence.
           The length of the returned value always matches the length
           of the sequence.
 Returns : reference to an array of meta data
 Args    : new value, string or array ref, optional
</pre> <h3>trace_text</h3>
<pre> Title   : trace_text
 Usage   : $trace_values  = $obj-&gt;trace_text($values_arrayref);
 Function: Variant of meta() and trace()  guarantied to return a string
           representation  of meta data. For details, see L&lt;meta&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>subtrace</h3>
<pre> Title   : subtrace
 Usage   : $subset_of_trace_values = $obj-&gt;subtrace(10, 20, $value_string);
           $subset_of_trace_values = $obj-&gt;subtrace(10, undef, $value_string);
 Function:
           Get and set method for meta data for subsequences.
           Numbering starts from 1 and the number is inclusive, ie 1-2
           are the first two residue of the sequence. Start cannot be
           larger than end but can be equal.
           If the second argument is missing the returned values
           should extend to the end of the sequence.
 Returns : A reference to an array
 Args    : integer, start position
           integer, end position, optional when a third argument present
           new value, optional
</pre> <h3>subtrace_text</h3>
<pre> Title   : subtrace_text
 Usage   : $meta_values  = $obj-&gt;subtrace_text(20, $value_string);
 Function: Variant of subtrace() returning a stringified
           representation  of meta data. For details, see L&lt;Bio::Seq::MetaI&gt;.
 Returns : a string
 Args    : new value, optional
</pre> <h3>trace_length</h3>
<pre> Title   : trace_length()
 Usage   : $trace_len  = $obj-&gt;trace_length();
 Function: return the number of elements in the trace set
 Returns : integer
 Args    : -
</pre> <h3>trace_is_flush</h3>
<pre> Title   : trace_is_flush
 Usage   : $trace_is_flush  = $obj-&gt;trace_is_flush()
 Function: Boolean to tell if the trace length equals the sequence length.
           Returns true if force_flush() is set.
 Returns : boolean 1 or 0
 Args    : none
</pre> <h3>get_trace_graph</h3>
<pre> Title    : get_trace_graph
 Usage    : @trace_values = $obj-&gt;get_trace_graph( -trace =&gt; 'a',
                                                   -scale =&gt; 100)
 Function : Returns array of raw trace values for a trace file, or
            false if no trace data exists.  Requires a value for trace
            to get either the a, g, c or t trace information, and an
            optional value for scale, which rescales the data between
            0 and the provided value, a scale value of '0' performs no
            scaling
 Returns  : Array or 0
 Args     : string, trace to retrieve, one of a, g, c or t integer,
            scale, for scaling of trace between 0 and scale, or 0 for
            no scaling, optional
</pre> <h3>threshold</h3>
<pre>  Title   : threshold
  Usage   : $qual-&gt;threshold($value);
  Function: Sets the quality threshold.
  Returns : an integer
  Args    : new value, optional
</pre>
<p>Value used by *clear_range* method below.</p> <h3>mask_below_threshold</h3>
<pre>  Title   : mask_below_threshold
  Usage   : $count = $obj-&gt;count_clear_ranges($threshold);
  Function: Counts number of ranges in the sequence where quality
            values are above the threshold
  Returns : count integer
  Args    : threshold integer, optional
</pre>
<p>Set threshold first using method threshold.</p> <h3>count_clear_ranges</h3>
<pre>  Title   : count_clear_ranges
  Usage   : $count = $obj-&gt;count_clear_ranges($threshold);
  Function: Counts number of ranges in the sequence where quality
            values are above the threshold
  Returns : count integer
  Args    : threshold integer, optional
</pre>
<p>Set threshold first using method threshold.</p> <h3>clear_ranges_length</h3>
<pre>  Title   : clear_ranges_length
  Usage   : $total_lenght = $obj-&gt;clear_ranges_length($threshold);
  Function: Return number of residues with quality values above
            the threshold in all clear ranges
  Returns : an integer
  Args    : threshold, optional
</pre>
<p>Set threshold first using method threshold.</p>
<p>I think this method needs a better name! count_high_quality_bases? or sum_clear_ranges?</p> <h3>get_clear_range</h3>
<pre>  Title   : get_clear_range
  Usage   : $newqualobj = $obj-&gt;get_clear_range($threshold);
  Function: Return longest subsequence that has quality values above
            the given threshold, or a default value of 13
  Returns : a new Bio::Seq::Quality object
  Args    : threshold, optional
</pre>
<p>Set threshold first using method threshold.</p>
<p>Note, this method could be implemented using some gaussian smoothing of the quality scores. Currently one base below the threshold is enough to end the clear range.</p> <h3>get_all_clean_ranges</h3>
<pre>  Title   : get_all_clean_ranges
  Usage   : @ranges = $obj-&gt;get_all_clean_ranges($minlength);
  Function: Return all ranges where quality values are above
            the threshold. Original ordering.
  Returns : an ordered array of new Bio::Seq::Quality objects
  Args    : minimum length , optional
</pre>
<p>Set threshold first using method threshold.</p>
