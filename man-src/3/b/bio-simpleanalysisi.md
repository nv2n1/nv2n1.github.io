---
title: "Bio::SimpleAnalysisI(3)"
name: "bio-simpleanalysisi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-simpleanalysisi/"
description: "Bio::SimpleAnalysisI – A simple interface to any (local or remote) analysis tool"
---

<p>Bio::SimpleAnalysisI – A simple interface to any (local or remote) analysis tool</p> <h2>SYNOPSIS</h2>
<p>This is an interface module - you do not instantiate it. Use other modules instead (those that implement this interface).</p><h2>DESCRIPTION</h2>
<p>This interface contains public methods for accessing and controlling local and remote analysis tools. It is meant to be used on the client side. The interface consists only of a necessary set of methods for synchronous invocation of analysis tools. For more complex set, including an asynchronous access, see interface &quot;Bio::AnalysisI&quot; (which inherits from this one, by the way).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Martin Senger (martin.senger@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Martin Senger and EMBL-EBI. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>http://www.ebi.ac.uk/Tools/webservices/soaplab/guide</dd>
</dl> <h2>APPENDIX</h2>
<p>This is actually the main documentation...</p>
<p>If you try to call any of these methods directly on this &quot;Bio::SimpleAnalysisI&quot; object you will get a <i>not implemented</i> error message.</p> <h3>analysis_name</h3>
<pre> Usage   : $tool-&gt;analysis_name;
 Returns : a name of this analysis
 Args    : none
</pre> <h3>analysis_spec</h3>
<pre> Usage   : $tool-&gt;analysis_spec;
 Returns : a hash reference describing this analysis
 Args    : none
</pre>
<p>The returned hash reference uses the following keys (not all of them always present, perhaps others present as well): &quot;name&quot;, &quot;type&quot;, &quot;version&quot;, &quot;supplier&quot;, &quot;installation&quot;, &quot;description&quot;.</p> <h3>input_spec</h3>
<pre> Usage   : $tool-&gt;input_spec;
 Returns : an array reference with hashes as elements
 Args    : none
</pre>
<p>The analysis input data are named, and can be also associated with a default value, with allowed values and with few other attributes. The names are important for feeding the analysis with the input data (the inputs are given to methods &quot;run&quot; and &quot;wait_for&quot; as name/value pairs).</p> <h3>result_spec</h3>
<pre> Usage   : $tool-&gt;result_spec;
 Returns : a hash reference with result names as keys
           and result types as values
 Args    : none
</pre>
<p>An analysis can produce several results, or the same result in several different formats. All such results are named and can be retrieved using their names by metod &quot;result&quot;.</p>
<p>Here is an example of the result specification:</p>

<pre>  $result_spec = {
          'outseq' =&gt; 'String',
          'report' =&gt; 'String',
          'detailed_status' =&gt; 'String'
        };
</pre> <h3>run</h3>
<pre> Usage   : $tool-&gt;run ( ['sequence=@my.seq', 'osformat=embl'] )
 Returns : $self
 Args    : data and parameters for this execution
           (in various formats)
</pre>
<p>Create a job, start it, and wait for its completion. The method is identical to the method &quot;wait_for&quot;. Why there are two methods doing the same? Because it is expected that the sub-classes may implement them differently (an example is an interface &quot;Bio::AnalysisI&quot; which uses method &quot;run&quot; for an asynchronous execution and method &quot;wait_for&quot; for a synchronous one.</p>
<p>Usually, after this call, you ask for results of the finished job:</p>

<pre>    $analysis-&gt;run (...)-&gt;result;
</pre>
<p>The input data and prameters for this execution can be specified in various ways:</p>
<dl> 
<dt>array reference</dt> 
<dd>The array has scalar elements of the form  <pre>   name = [[@]value]
    </pre> <p>where &quot;name&quot; is the name of an input data or input parameter (see method &quot;input_spec&quot; for finding what names are recognized by this analysis) and &quot;value&quot; is a value for this data/parameter. If &quot;value&quot; is missing a 1 is assumed (which is convenient for the boolean options). If &quot;value&quot; starts with &quot;@&quot; it is treated as a local filename, and its contents is used as the data/parameter value.</p> </dd> 
<dt>hash reference</dt> 
<dd>The same as with the array reference but now there is no need to use an equal sign. The hash keys are input names and hash values their data. The values can again start with a &quot;@&quot; sign indicating a local filename.</dd>
</dl> <h3>wait_for</h3>
<pre> Usage   : $tool-&gt;wait_for ( { 'sequence' =&gt; '@my,file' } )
 Returns : $self
 Args    : the same as for method 'run'
</pre>
<p>Create a job, start it and wait for its completion. The method is identical to the method &quot;run&quot;. See details in the &quot;run&quot; method.</p> <h3>status</h3>
<pre> Usage   : $tool-&gt;status
 Returns : string describing a status of the execution
 Args    : none
</pre>
<p>It returns one of the following strings (and perhaps more if a server implementation extended possible job states):</p>

<pre>   CREATED              (not run yet)
   COMPLETED            (run and finished normally)
   TERMINATED_BY_ERROR  (run and finished with an error or a signal)
</pre> <h3>result</h3>
<pre> Usage   : $job-&gt;result (...)
 Returns : a result created by running an analysis
 Args    : none (but an implementation may choose
           to add arguments for instructions how to process
           the raw result)
</pre>
<p>The method returns a scalar representing a result of an executed job. If the job was terminated by an error the result may contain an error message instead of the real data (or both, depending on the implementation).</p>
