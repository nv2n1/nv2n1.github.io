---
title: "Bio::AnalysisI(3)"
name: "bio-analysisi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-analysisi/"
description: "Bio::AnalysisI – An interface to any (local or remote) analysis tool"
---

<p>Bio::AnalysisI – An interface to any (local or remote) analysis tool</p> <h2>SYNOPSIS</h2>
<p>This is an interface module - you do not instantiate it. Use "Bio::Tools::Run::Analysis" module:</p><pre><code>  use Bio::Tools::Run::Analysis;
  my $tool = Bio::Tools::Run::Analysis-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This interface contains all public methods for accessing and controlling local and remote analysis tools. It is meant to be used on the client side.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>http://www.ebi.ac.uk/Tools/webservices/soaplab/guide</p> <h2>APPENDIX</h2>
<p>This is actually the main documentation...</p>
<p>If you try to call any of these methods directly on this &quot;Bio::AnalysisI&quot; object you will get a <i>not implemented</i> error message. You need to call them on a &quot;Bio::Tools::Run::Analysis&quot; object instead.</p> <h3>analysis_name</h3>
<pre> Usage   : $tool-&gt;analysis_name;
 Returns : a name of this analysis
 Args    : none
</pre> <h3>analysis_spec</h3>
<pre> Usage   : $tool-&gt;analysis_spec;
 Returns : a hash reference describing this analysis
 Args    : none
</pre>
<p>The returned hash reference uses the following keys (not all of them always present, perhaps others present as well): &quot;name&quot;, &quot;type&quot;, &quot;version&quot;, &quot;supplier&quot;, &quot;installation&quot;, &quot;description&quot;.</p>
<p>Here is an example output:</p>

<pre>  Analysis 'edit.seqret':
        installation =&gt; EMBL-EBI
        description =&gt; Reads and writes (returns) sequences
        supplier =&gt; EMBOSS
        version =&gt; 2.6.0
        type =&gt; edit
        name =&gt; seqret
</pre> <h3>describe</h3>
<pre> Usage   : $tool-&gt;analysis_spec;
 Returns : an XML detailed description of this analysis
 Args    : none
</pre>
<p>The returned XML string contains metadata describing this analysis service. It includes also metadata returned (and easier used) by method &quot;analysis_spec&quot;, &quot;input_spec&quot; and &quot;result_spec&quot;.</p>
<p>The DTD used for returned metadata is based on the adopted standard (BSA specification for analysis engine):</p>

<pre>  &lt;!ELEMENT DsLSRAnalysis (analysis)+&gt;
  &lt;!ELEMENT analysis (description?, input*, output*, extension?)&gt;
  &lt;!ATTLIST analysis
      type          CDATA #REQUIRED
      name          CDATA #IMPLIED
      version       CDATA #IMPLIED
      supplier      CDATA #IMPLIED
      installation  CDATA #IMPLIED&gt;
  &lt;!ELEMENT description ANY&gt;
  &lt;!ELEMENT extension ANY&gt;
  &lt;!ELEMENT input (default?, allowed*, extension?)&gt;
  &lt;!ATTLIST input
      type          CDATA #REQUIRED
      name          CDATA #REQUIRED
      mandatory     (true|false) &quot;false&quot;&gt;
  &lt;!ELEMENT default (#PCDATA)&gt;
  &lt;!ELEMENT allowed (#PCDATA)&gt;
  &lt;!ELEMENT output (extension?)&gt;
  &lt;!ATTLIST output
      type          CDATA #REQUIRED
      name          CDATA #REQUIRED&gt;
</pre>
<p>But the DTD may be extended by provider-specific metadata. For example, the EBI experimental SOAP-based service on top of EMBOSS uses DTD explained at &quot;http://www.ebi.ac.uk/~senger/applab&quot;.</p> <h3>input_spec</h3>
<pre> Usage   : $tool-&gt;input_spec;
 Returns : an array reference with hashes as elements
 Args    : none
</pre>
<p>The analysis input data are named, and can be also associated with a default value, with allowed values and with few other attributes. The names are important for feeding the service with the input data (the inputs are given to methods &quot;create_job&quot;, &quot;Bio::AnalysisI|run&quot;, and/or &quot;Bio::AnalysisI|wait_for&quot; as name/value pairs).</p>
<p>Here is a (slightly shortened) example of an input specification:</p>

<pre> $input_spec = [
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'sequence_usa'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'sequence_direct_data'
          },
          {
            'mandatory' =&gt; 'false',
            'allowed_values' =&gt; [
                                  'gcg',
                                  'gcg8',
                                  ...
                                  'raw'
                                ],
            'type' =&gt; 'String',
            'name' =&gt; 'sformat'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'sbegin'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'send'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'sprotein'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'snucleotide'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'sreverse'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'slower'
          },
          {
            'mandatory' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'supper'
          },
          {
            'mandatory' =&gt; 'false',
            'default' =&gt; 'false',
            'type' =&gt; 'String',
            'name' =&gt; 'firstonly'
          },
          {
            'mandatory' =&gt; 'false',
            'default' =&gt; 'fasta',
            'allowed_values' =&gt; [
                                  'gcg',
                                  'gcg8',
                                  'embl',
                                  ...
                                  'raw'
                                ],
            'type' =&gt; 'String',
            'name' =&gt; 'osformat'
          }
        ];
</pre> <h3>result_spec</h3>
<pre> Usage   : $tool-&gt;result_spec;
 Returns : a hash reference with result names as keys
           and result types as values
 Args    : none
</pre>
<p>The analysis results are named and can be retrieved using their names by methods &quot;results&quot; and &quot;result&quot;.</p>
<p>Here is an example of the result specification (again for the service <i>edit.seqret</i>):</p>

<pre>  $result_spec = {
          'outseq' =&gt; 'String',
          'report' =&gt; 'String',
          'detailed_status' =&gt; 'String'
        };
</pre> <h3>create_job</h3>
<pre> Usage   : $tool-&gt;create_job ( {'sequence'=&gt;'tatat'} )
 Returns : Bio::Tools::Run::Analysis::Job
 Args    : data and parameters for this execution
           (in various formats)
</pre>
<p>Create an object representing a single execution of this analysis tool.</p>
<p>Call this method if you wish to &quot;stage the scene&quot; - to create a job with all input data but without actually running it. This method is called automatically from other methods (&quot;Bio::AnalysisI|run&quot; and &quot;Bio::AnalysisI|wait_for&quot;) so usually you do not need to call it directly.</p>
<p>The input data and prameters for this execution can be specified in various ways:</p>
<dl> 
<dt>array reference</dt> 
<dd>The array has scalar elements of the form  <pre>   name = [[@]value]
    </pre> <p>where &quot;name&quot; is the name of an input data or input parameter (see method &quot;input_spec&quot; for finding what names are recognized by this analysis) and &quot;value&quot; is a value for this data/parameter. If &quot;value&quot; is missing a 1 is assumed (which is convenient for the boolean options). If &quot;value&quot; starts with &quot;@&quot; it is treated as a local filename, and its contents is used as the data/parameter value.</p> </dd> 
<dt>hash reference</dt> 
<dd>The same as with the array reference but now there is no need to use an equal sign. The hash keys are input names and hash values their data. The values can again start with a &quot;@&quot; sign indicating a local filename.</dd> 
<dt>scalar</dt> 
<dd>In this case, the parameter represents a job ID obtained in some previous invocation - such job already exists on the server side, and we are just re-creating it here using the same job ID. <p><i>TBD: here we should allow the same by using a reference to the</i> <i>Bio::Tools::Run::Analysis::Job object.</i></p> </dd> 
<dt>undef</dt> 
<dd>Finally, if the parameter is undefined, ask server to create an empty job. The input data may be added later using &quot;set_data...&quot; method(s) - see scripts/papplmaker.PLS for details.</dd>
</dl> <h3>run</h3>
<pre> Usage   : $tool-&gt;run ( ['sequence=@my.seq', 'osformat=embl'] )
 Returns : Bio::Tools::Run::Analysis::Job,
           representing started job (an execution)
 Args    : the same as for create_job
</pre>
<p>Create a job and start it, but do not wait for its completion.</p> <h3>wait_for</h3>
<pre> Usage   : $tool-&gt;wait_for ( { 'sequence' =&gt; '@my,file' } )
 Returns : Bio::Tools::Run::Analysis::Job,
           representing finished job
 Args    : the same as for create_job
</pre>
<p>Create a job, start it and wait for its completion.</p>
<p>Note that this is a blocking method. It returns only after the executed job finishes, either normally or by an error.</p>
<p>Usually, after this call, you ask for results of the finished job:</p>

<pre>    $analysis-&gt;wait_for (...)-&gt;results;
</pre> <h2>Module Bio::AnalysisI::JobI</h2>
<p>An interface to the public methods provided by &quot;Bio::Tools::Run::Analysis::Job&quot; objects.</p>
<p>The &quot;Bio::Tools::Run::Analysis::Job&quot; objects represent a created, running, or finished execution of an analysis tool.</p>
<p>The factory for these objects is module &quot;Bio::Tools::Run::Analysis&quot; where the following methods return an &quot;Bio::Tools::Run::Analysis::Job&quot; object:</p>

<pre>    create_job   (returning a prepared job)
    run          (returning a running job)
    wait_for     (returning a finished job)
</pre> <h3>id</h3>
<pre> Usage   : $job-&gt;id;
 Returns : this job ID
 Args    : none
</pre>
<p>Each job (an execution) is identifiable by this unique ID which can be used later to re-create the same job (in other words: to re-connect to the same job). It is useful in cases when a job takes long time to finish and your client program does not want to wait for it within the same session.</p> <h3>Bio::AnalysisI::JobI::run</h3>
<pre> Usage   : $job-&gt;run
 Returns : itself
 Args    : none
</pre>
<p>It starts previously created job. The job already must have all input data filled-in. This differs from the method of the same name of the &quot;Bio::Tools::Run::Analysis&quot; object where the &quot;Bio::AnalysisI::JobI::run&quot; method creates also a new job allowing to set input data.</p> <h3>Bio::AnalysisI::JobI::wait_for</h3>
<pre> Usage   : $job-&gt;wait_for
 Returns : itself
 Args    : none
</pre>
<p>It waits until a previously started execution of this job finishes.</p> <h3>terminate</h3>
<pre> Usage   : $job-&gt;terminate
 Returns : itself
 Args    : none
</pre>
<p>Stop the currently running job (represented by this object). This is a definitive stop, there is no way to resume it later.</p> <h3>last_event</h3>
<pre> Usage   : $job-&gt;last_event
 Returns : an XML string
 Args    : none
</pre>
<p>It returns a short XML document showing what happened last with this job. This is the used DTD:</p>

<pre>   &lt;!-- place for extensions --&gt;
   &lt;!ENTITY % event_body_template &quot;(state_changed | heartbeat_progress | percent_progress | time_progress | step_progress)&quot;&gt;
   &lt;!ELEMENT analysis_event (message?, (%event_body_template;)?)&gt;
   &lt;!ATTLIST analysis_event
       timestamp  CDATA #IMPLIED&gt;
   &lt;!ELEMENT message (#PCDATA)&gt;
   &lt;!ELEMENT state_changed EMPTY&gt;
   &lt;!ENTITY % analysis_state &quot;created | running | completed | terminated_by_request | terminated_by_error&quot;&gt;
   &lt;!ATTLIST state_changed
       previous_state  (%analysis_state;) &quot;created&quot;
       new_state       (%analysis_state;) &quot;created&quot;&gt;
   &lt;!ELEMENT heartbeat_progress EMPTY&gt;
   &lt;!ELEMENT percent_progress EMPTY&gt;
   &lt;!ATTLIST percent_progress
       percentage CDATA #REQUIRED&gt;
   &lt;!ELEMENT time_progress EMPTY&gt;
   &lt;!ATTLIST time_progress
       remaining CDATA #REQUIRED&gt;
   &lt;!ELEMENT step_progress EMPTY&gt;
   &lt;!ATTLIST step_progress
       total_steps      CDATA #IMPLIED
       steps_completed CDATA #REQUIRED&gt;
</pre>
<p>Here is an example what is returned after a job was created and started, but before it finishes (note that the example uses an analysis 'showdb' which does not need any input data):</p>

<pre>   use Bio::Tools::Run::Analysis;
   print new Bio::Tools::Run::Analysis (-name =&gt; 'display.showdb')
             -&gt;run
             -&gt;last_event;
</pre>
<p>It prints:</p>

<pre>   &lt;?xml version = &quot;1.0&quot;?&gt;
   &lt;analysis_event&gt;
     &lt;message&gt;Mar 3, 2003 5:14:46 PM (Europe/London)&lt;/message&gt;
     &lt;state_changed previous_state=&quot;created&quot; new_state=&quot;running&quot;/&gt;
   &lt;/analysis_event&gt;
</pre>
<p>The same example but now after it finishes:</p>

<pre>   use Bio::Tools::Run::Analysis;
   print new Bio::Tools::Run::Analysis (-name =&gt; 'display.showdb')
             -&gt;wait_for
             -&gt;last_event;
   &lt;?xml version = &quot;1.0&quot;?&gt;
   &lt;analysis_event&gt;
     &lt;message&gt;Mar 3, 2003 5:17:14 PM (Europe/London)&lt;/message&gt;
     &lt;state_changed previous_state=&quot;running&quot; new_state=&quot;completed&quot;/&gt;
   &lt;/analysis_event&gt;
</pre> <h3>status</h3>
<pre> Usage   : $job-&gt;status
 Returns : string describing the job status
 Args    : none
</pre>
<p>It returns one of the following strings (and perhaps more if a server implementation extended possible job states):</p>

<pre>   CREATED
   RUNNING
   COMPLETED
   TERMINATED_BY_REQUEST
   TERMINATED_BY_ERROR
</pre> <h3>created</h3>
<pre> Usage   : $job-&gt;created (1)
 Returns : time when this job was created
 Args    : optional
</pre>
<p>Without any argument it returns a time of creation of this job in seconds, counting from the beginning of the UNIX epoch (1.1.1970). With a true argument it returns a formatted time, using rules described in &quot;Bio::Tools::Run::Analysis::Utils::format_time&quot;.</p> <h3>started</h3>
<pre> Usage   : $job-&gt;started (1)
 Returns : time when this job was started
 Args    : optional
</pre>
<p>See &quot;created&quot;.</p> <h3>ended</h3>
<pre> Usage   : $job-&gt;ended (1)
 Returns : time when this job was terminated
 Args    : optional
</pre>
<p>See &quot;created&quot;.</p> <h3>elapsed</h3>
<pre> Usage   : $job-&gt;elapsed
 Returns : elapsed time of the execution of the given job
           (in milliseconds), or 0 of job was not yet started
 Args    : none
</pre>
<p>Note that some server implementations cannot count in millisecond - so the returned time may be rounded to seconds.</p> <h3>times</h3>
<pre> Usage   : $job-&gt;times ('formatted')
 Returns : a hash reference with all time characteristics
 Args    : optional
</pre>
<p>It is a convenient method returning a hash reference with the following keys:</p>

<pre>   created
   started
   ended
   elapsed
</pre>
<p>See &quot;create&quot; for remarks on time formatting.</p>
<p>An example - both for unformatted and formatted times:</p>

<pre>   use Data::Dumper;
   use Bio::Tools::Run::Analysis;
   my $rh = Bio::Tools::Run::Analysis-&gt;new(-name =&gt; 'nucleic_cpg_islands.cpgplot')
             -&gt;wait_for ( { 'sequence_usa' =&gt; 'embl:hsu52852' } )
             -&gt;times (1);
   print Data::Dumper-&gt;Dump ( [$rh], ['Times']);
   $rh = Bio::Tools::Run::Analysis-&gt;new(-name =&gt; 'nucleic_cpg_islands.cpgplot')
             -&gt;wait_for ( { 'sequence_usa' =&gt; 'embl:AL499624' } )
             -&gt;times;
   print Data::Dumper-&gt;Dump ( [$rh], ['Times']);
   $Times = {
           'ended'   =&gt; 'Mon Mar  3 17:52:06 2003',
           'started' =&gt; 'Mon Mar  3 17:52:05 2003',
           'elapsed' =&gt; '1000',
           'created' =&gt; 'Mon Mar  3 17:52:05 2003'
         };
   $Times = {
           'ended'   =&gt; '1046713961',
           'started' =&gt; '1046713926',
           'elapsed' =&gt; '35000',
           'created' =&gt; '1046713926'
         };
</pre> <h3>results</h3>
<pre> Usage   : $job-&gt;results (...)
 Returns : one or more results created by this job
 Args    : various, see belou
</pre>
<p>This is a complex method trying to make sense for all kinds of results. Especially it tries to help to put binary results (such as images) into local files. Generally it deals with fhe following facts:</p>
<ul> <li>Each analysis tool may produce more results.</li> <li>Some results may contain binary data not suitable for printing into a terminal window.</li> <li>Some results may be split into variable number of parts (this is mainly true for the image results that can consist of more *.png files).</li>
</ul>
<p>Note also that results have names to distinguish if there are more of them. The names can be obtained by method &quot;result_spec&quot;.</p>
<p>Here are the rules how the method works:</p>

<pre>    Retrieving NAMED results:
    -------------------------
     results ('name1', ...)   =&gt; return results as they are, no storing into files
     results ( { 'name1' =&gt; 'filename', ... } )  =&gt; store into 'filename', return 'filename'
     results ( 'name1=filename', ...)            =&gt; ditto
     results ( { 'name1' =&gt; '-', ... } )         =&gt; send result to the STDOUT, do not return anything
     results ( 'name1=-', ...)                   =&gt; ditto
     results ( { 'name1' =&gt; '@', ... } )  =&gt; store into file whose name is invented by
                                             this method, perhaps using RESULT_NAME_TEMPLATE env
     results ( 'name1=@', ...)            =&gt; ditto
     results ( { 'name1' =&gt; '?', ... } )  =&gt; find of what type is this result and then use
                                             {'name1'=&gt;'@' for binary files, and a regular
                                             return for non-binary files
     results ( 'name=?', ...)             =&gt; ditto
    Retrieving ALL results:
    -----------------------
     results()     =&gt; return all results as they are, no storing into files
     results ('@') =&gt; return all results, as if each of them given
                      as {'name' =&gt; '@'} (see above)
     results ('?') =&gt; return all results, as if each of them given
                      as {'name' =&gt; '?'} (see above)
    Misc:
    -----
     * any result can be returned as a scalar value, or as an array reference
       (the latter is used for results consisting of more parts, such images);
       this applies regardless whether the returned result is the result itself
       or a filename created for the result
     * look in the documentation of the C&lt;panalysis[.PLS]&gt; script for examples
       (especially how to use various templates for inventing file names)
</pre> <h3>result</h3>
<pre> Usage   : $job-&gt;result (...)
 Returns : the first result
 Args    : see 'results'
</pre> <h3>remove</h3>
<pre> Usage   : $job-&gt;remove
 Returns : 1
 Args    : none
</pre>
<p>The job object is not actually removed in this time but it is marked (setting 1 to &quot;_destroy_on_exit&quot; attribute) as ready for deletion when the client program ends (including a request to server to forget the job mirror object on the server side).</p>
