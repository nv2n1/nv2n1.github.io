---
title: "Bio::SearchIO::blast(3)"
name: "bio-searchio-blast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-blast/"
description: "Bio::SearchIO::blast – Event generator for event based parsing of blast reports"
---

<p>Bio::SearchIO::blast – Event generator for event based parsing of blast reports</p> <h2>SYNOPSIS</h2>
<pre><code>   # Do not use this object directly - it is used as part of the
   # Bio::SearchIO system.
    use Bio::SearchIO;
    my $searchio = Bio::SearchIO-&gt;new(-format =&gt; 'blast',
                                     -file   =&gt; 't/data/ecolitst.bls');
    while( my $result = $searchio-&gt;next_result ) {
        while( my $hit = $result-&gt;next_hit ) {
            while( my $hsp = $hit-&gt;next_hsp ) {
                # ...
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulated the necessary methods for generating events suitable for building Bio::Search objects from a BLAST report file. Read the Bio::SearchIO for more information about how to use this.</p>
<p>This driver can parse:</p>
<ul> <li>NCBI produced plain text BLAST reports from blastall, this also includes PSIBLAST, PSITBLASTN, RPSBLAST, and bl2seq reports. NCBI XML BLAST output is parsed with the blastxml SearchIO driver</li> <li>WU-BLAST all reports</li> <li>Jim Kent's BLAST-like output from his programs (BLASTZ, BLAT)</li> <li>BLAST-like output from Paracel BTK output</li>
</ul> <h3>bl2seq parsing</h3>
<p>Since I cannot differentiate between BLASTX and TBLASTN since bl2seq doesn't report the algorithm used - I assume it is BLASTX by default - you can supply the program type with -report_type in the SearchIO constructor i.e.</p>

<pre>  my $parser = Bio::SearchIO-&gt;new(-format =&gt; 'blast',
                                 -file =&gt; 'bl2seq.tblastn.report',
                                 -report_type =&gt; 'tblastn');
</pre>
<p>This only really affects where the frame and strand information are put - they will always be on the $hsp-&gt;query instead of on the $hsp-&gt;hit part of the feature pair for blastx and tblastn bl2seq produced reports. Hope that's clear...</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email Jason Stajich jason-at-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Steve Chervitz sac-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::blast-&gt;new(%args);
 Function: Builds a new Bio::SearchIO::blast object
 Returns : Bio::SearchIO::blast
 Args    : Key-value pairs:
           -fh/-file =&gt; filehandle/filename to BLAST file
           -format   =&gt; 'blast'
           -report_type =&gt; 'blastx', 'tblastn', etc -- only for bl2seq
                           reports when you want to distinguish between
                           tblastn and blastx reports (this only controls
                           where the frame information is put - on the query
                           or subject object.
           -inclusion_threshold =&gt; e-value threshold for inclusion in the
                                   PSI-BLAST score matrix model (blastpgp)
           -signif      =&gt; float or scientific notation number to be used
                           as a P- or Expect value cutoff
           -score       =&gt; integer or scientific notation number to be used
                           as a blast score value cutoff
           -bits        =&gt; integer or scientific notation number to be used
                           as a bit score value cutoff
           -hit_filter  =&gt; reference to a function to be used for
                           filtering hits based on arbitrary criteria.
                           All hits of each BLAST report must satisfy
                           this criteria to be retained.
                           If a hit fails this test, it is ignored.
                           This function should take a
                           Bio::Search::Hit::BlastHit.pm object as its first
                           argument and return true
                           if the hit should be retained.
                           Sample filter function:
                              -hit_filter =&gt; sub { $hit = shift;
                                                   $hit-&gt;gaps == 0; },
                           (Note: -filt_func is synonymous with -hit_filter)
           -overlap     =&gt; integer. The amount of overlap to permit between
                           adjacent HSPs when tiling HSPs. A reasonable value is 2.
                           Default = $Bio::SearchIO::blast::MAX_HSP_OVERLAP.
            The following criteria are not yet supported:
            (these are probably best applied within this module rather than in the
             event handler since they would permit the parser to take some shortcuts.)
           -check_all_hits =&gt; boolean. Check all hits for significance against
                              significance criteria.  Default = false.
                              If false, stops processing hits after the first
                              non-significant hit or the first hit that fails
                              the hit_filter call. This speeds parsing,
                              taking advantage of the fact that the hits
                              are processed in the order they appear in the report.
           -min_query_len =&gt; integer to be used as a minimum for query sequence length.
                             Reports with query sequences below this length will
                             not be processed. Default = no minimum length.
           -best        =&gt; boolean. Only process the best hit of each report;
                           default = false.
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>_will_handle</h3>
<pre> Title   : _will_handle
 Usage   : Private method. For internal use only.
              if( $self-&gt;_will_handle($type) ) { ... }
 Function: Provides an optimized way to check whether or not an element of a
           given type is to be handled.
 Returns : Reference to EventHandler object if the element type is to be handled.
           undef if the element type is not to be handled.
 Args    : string containing type of element.
</pre>
<p>Optimizations:</p>
<dl> 
<dt>1.</dt> 
<dd>Using the cached pointer to the EventHandler to minimize repeated lookups.</dd> 
<dt>2.</dt> 
<dd>Caching the will_handle status for each type that is encountered so that it only need be checked by calling handler-&gt;will_handle($type) once.</dd>
</dl>
<p>This does not lead to a major savings by itself (only 5-10%). In combination with other optimizations, or for large parse jobs, the savings good be significant.</p>
<p>To test against the unoptimized version, remove the parentheses from around the third term in the ternary &quot; ? : &quot; operator and add two calls to $self-&gt;<b>_eventHandler()</b>.</p> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;start_element
 Function: Handles a start element event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>end_element</h3>
<pre> Title   : end_element
 Usage   : $eventgenerator-&gt;end_element
 Function: Handles an end element event
 Returns : hashref with an element's worth of data
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>element</h3>
<pre> Title   : element
 Usage   : $eventhandler-&gt;element({'Name' =&gt; $name, 'Data' =&gt; $str});
 Function: Convenience method that calls start_element, characters, end_element
 Returns : none
 Args    : Hash ref with the keys 'Name' and 'Data'
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : $eventgenerator-&gt;characters($str)
 Function: Send a character events
 Returns : none
 Args    : string
</pre> <h3>within_element</h3>
<pre> Title   : within_element
 Usage   : if( $eventgenerator-&gt;within_element($element) ) {}
 Function: Test if we are within a particular element
           This is different than 'in' because within can be tested
           for a whole block.
 Returns : boolean
 Args    : string element name
</pre>
<p>See Also: in_element</p> <h3>in_element</h3>
<pre> Title   : in_element
 Usage   : if( $eventgenerator-&gt;in_element($element) ) {}
 Function: Test if we are in a particular element
           This is different than 'within_element' because within
           can be tested for a whole block.
 Returns : boolean
 Args    : string element name
</pre>
<p>See Also: within_element</p> <h3>start_document</h3>
<pre> Title   : start_document
 Usage   : $eventgenerator-&gt;start_document
 Function: Handle a start document event
 Returns : none
 Args    : none
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Usage   : $eventgenerator-&gt;end_document
 Function: Handles an end document event
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>inclusion_threshold</h3>
<pre> Title   : inclusion_threshold
 Usage   : my $incl_thresh = $isreb-&gt;inclusion_threshold;
         : $isreb-&gt;inclusion_threshold(1e-5);
 Function: Get/Set the e-value threshold for inclusion in the PSI-BLAST
           score matrix model (blastpgp) that was used for generating the reports
           being parsed.
 Returns : number (real)
           Default value: $Bio::SearchIO::IteratedSearchResultEventBuilder::DEFAULT_INCLUSION_THRESHOLD
 Args    : number (real)  (e.g., 0.0001 or 1e-4 )
</pre> <h3>max_significance</h3>
<pre> Usage     : $obj-&gt;max_significance();
 Purpose   : Set/Get the P or Expect value used as significance screening cutoff.
             This is the value of the -signif parameter supplied to new().
             Hits with P or E-value above this are skipped.
 Returns   : Scientific notation number with this format: 1.0e-05.
 Argument  : Scientific notation number or float (when setting)
 Comments  : Screening of significant hits uses the data provided on the
           : description line. For NCBI BLAST1 and WU-BLAST, this data
           : is P-value. for NCBI BLAST2 it is an Expect value.
</pre> <h3>signif</h3>
<p>Synonym for <b>max_significance()</b></p> <h3>min_score</h3>
<pre> Usage     : $obj-&gt;min_score();
 Purpose   : Set/Get the Blast score used as screening cutoff.
             This is the value of the -score parameter supplied to new().
             Hits with scores below this are skipped.
 Returns   : Integer or scientific notation number.
 Argument  : Integer or scientific notation number (when setting)
 Comments  : Screening of significant hits uses the data provided on the
           : description line.
</pre> <h3>min_query_length</h3>
<pre> Usage     : $obj-&gt;min_query_length();
 Purpose   : Gets the query sequence length used as screening criteria.
             This is the value of the -min_query_len parameter supplied to new().
             Hits with sequence length below this are skipped.
 Returns   : Integer
 Argument  : n/a
</pre> <h3>best_hit_only</h3>
<pre> Title     : best_hit_only
 Usage     : print &quot;only getting best hit.\n&quot; if $obj-&gt;best_hit_only;
 Purpose   : Set/Get the indicator for whether or not to process only
           : the best BlastHit.
 Returns   : Boolean (1 | 0)
 Argument  : Boolean (1 | 0) (when setting)
</pre> <h3>check_all_hits</h3>
<pre> Title     : check_all_hits
 Usage     : print &quot;checking all hits.\n&quot; if $obj-&gt;check_all_hits;
 Purpose   : Set/Get the indicator for whether or not to process all hits.
           : If false, the parser will stop processing hits after the
           : the first non-significance hit or the first hit that fails
           : any hit filter.
 Returns   : Boolean (1 | 0)
 Argument  : Boolean (1 | 0) (when setting)
</pre>
