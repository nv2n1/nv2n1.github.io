---
title: "Bio::Seq::TraceI(3)"
name: "bio-seq-tracei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seq-tracei/"
description: "Bio::Seq::TraceI – Interface definition for a Bio::Seq::Trace"
---

<p>Bio::Seq::TraceI – Interface definition for a Bio::Seq::Trace</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Bio::Seq::Qual compliant object somehow
          $st = &amp;get_object_somehow();
    # to test this is a seq object
          $st-&gt;isa("Bio::Seq::TraceI") 
               || $obj-&gt;throw("$obj does not implement the Bio::Seq::TraceI interface");
          # set the trace for T to be @trace_points
     my $arrayref = $st-&gt;trace("T",\@trace_points);
          # get the trace points for "C"
     my $arrayref = $st-&gt;trace("C");
          # get a subtrace for "G" from 10 to 100 
     $arrayref = $st-&gt;subtrace("G",10,100);
          # what is the trace value for "A" at position 355?
     my $trace_calue = $st-&gt;traceat("A",355);
          # create a false trace for "A" with $accuracy
     $arrayref = $st-&gt;false_trace("A",Bio::Seq::Quality, $accuracy);
          # does this trace have entries for each base?
     $bool = $st-&gt;is_complete();
          # how many entries are there in this trace?
     $length = $st-&gt;length();</code></pre><h2>DESCRIPTION</h2>
<p>This object defines an abstract interface to basic trace information. This information may have come from an ABI- or scf- formatted file or may have been made up.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chad Matsalla</h2>
<p>Email bioinformatics@dieselwurks.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Implementation Specific Functions</h2>
<p>These functions are the ones that a specific implementation must define.</p> <h3>trace($base,\@new_values)</h3>
<pre> Title   : trace($base,\@new_values)
 Usage   : @trace_Values  = @{$obj-&gt;trace($base,\@new_values)};
 Function: Returns the trace values as a reference to an array containing the
     trace values. The individual elements of the trace array are not validated
     and can be any numeric value.
 Returns : A reference to an array.
 Status  : 
Arguments: $base : which color channel would you like the trace values for?
               - $base must be one of &quot;A&quot;,&quot;T&quot;,&quot;G&quot;,&quot;C&quot;
          \@new_values : a reference to an array of values containing trace
               data for this base
</pre> <h3>subtrace($base,$start,$end)</h3>
<pre> Title   : subtrace($base,$start,$end)
 Usage   : @subset_of_traces = @{$obj-&gt;subtrace(&quot;A&quot;,10,40)};
 Function: returns the trace values from $start to $end, where the
        first value is 1 and the number is inclusive, ie 1-2 are the first
        two trace values of this base. Start cannot be larger than end but can
        be equal.
 Returns : A reference to an array.
 Args    : $base: &quot;A&quot;,&quot;T&quot;,&quot;G&quot; or &quot;C&quot;
          $start: a start position
          $end  : an end position
</pre> <h3><b>can_call_new()</b></h3>
<pre> Title   : can_call_new()
 Usage   : if( $obj-&gt;can_call_new ) {
             $newobj = $obj-&gt;new( %param );
         }
 Function: can_call_new returns 1 or 0 depending on whether an
        implementation allows new constructor to be called. If a new
        constructor is allowed, then it should take the followed hashed
        constructor list.
           $myobject-&gt;new( -qual =&gt; $quality_as_string,
                           -display_id  =&gt; $id,
                           -accession_number =&gt; $accession,
                           );
 Example :
 Returns : 1 or 0
 Args    :
</pre> <h3>traceat($channel,$position)</h3>
<pre> Title   : qualat($channel,$position)
 Usage   : $trace = $obj-&gt;traceat(500);
 Function: Return the trace value at the given location, where the
        first value is 1 and the number is inclusive, ie 1-2 are the first
        two bases of the sequence. Start cannot be larger than end but can
        be equal.
 Returns : A scalar.
 Args    : A base and a position.
</pre> <h3><b>length()</b></h3>
<pre> Title   : length()
 Usage   : $length = $obj-&gt;length(&quot;A&quot;);
 Function: Return the length of the array holding the trace values for the &quot;A&quot;
     channel. A check should be done to make sure that this Trace object
     is_complete() before doing this to prevent hazardous results.
 Returns : A scalar (the number of elements in the quality array).
 Args    : If used, get the traces from that channel. Default to &quot;A&quot;
</pre> <h3>trace_indices($new_indices)</h3>
<pre> Title   : trace_indices($new_indices)
 Usage   : $indices = $obj-&gt;trace_indices($new_indices);
 Function: Return the trace iindex points for this object.
 Returns : A scalar
 Args    : If used, the trace indices will be set to the provided value.
</pre>
