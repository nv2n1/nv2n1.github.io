---
title: "Bio::SearchIO::fasta(3)"
name: "bio-searchio-fasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-fasta/"
description: "Bio::SearchIO::fasta – A SearchIO parser for FASTA results"
---

<p>Bio::SearchIO::fasta – A SearchIO parser for FASTA results</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do not use this object directly, use it through the SearchIO system
   use Bio::SearchIO;
   my $searchio = Bio::SearchIO-&gt;new(-format =&gt; 'fasta',
                    -file   =&gt; 'report.FASTA');
   while( my $result = $searchio-&gt;next_result ) {
    # ... do what you would normally doi with Bio::SearchIO.
   }</code></pre><h2>DESCRIPTION</h2>
<p>This object contains the event based parsing code for FASTA format reports. It creates Bio::Search::HSP::FastaHSP objects instead of Bio::Search::HSP::GenericHSP for the HSP objects.</p>
<p>This module will parse -m 9 -d 0 output as well as default m 1 output from FASTA as well as SSEARCH.</p>
<p>Also see the SearchIO HOWTO: &lt;http://bioperl.org/howtos/SearchIO_HOWTO.html&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich, Aaron Mackey, William Pearson</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::fasta-&gt;new();
 Function: Builds a new Bio::SearchIO::fasta object
 Returns : Bio::SearchIO::fasta
 Args    : -idlength - set ID length to something other
                       than the default (6), this is only
                       necessary if you have compiled FASTA
                       with a new default id length to display
                       in the HSP alignment blocks
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;start_element
 Function: Handles a start element event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>end_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;end_element
 Function: Handles an end element event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>element</h3>
<pre> Title   : element
 Usage   : $eventhandler-&gt;element({'Name' =&gt; $name, 'Data' =&gt; $str});
 Function: Convience method that calls start_element, characters, end_element
 Returns : none
 Args    : Hash ref with the keys 'Name' and 'Data'
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : $eventgenerator-&gt;characters($str)
 Function: Send a character events
 Returns : none
 Args    : string
</pre> <h3>_mode</h3>
<pre> Title   : _mode
 Usage   : $obj-&gt;_mode($newval)
 Function:
 Example :
 Returns : value of _mode
 Args    : newvalue (optional)
</pre> <h3>within_element</h3>
<pre> Title   : within_element
 Usage   : if( $eventgenerator-&gt;within_element($element) ) {}
 Function: Test if we are within a particular element
           This is different than 'in' because within can be tested
           for a whole block.
 Returns : boolean
 Args    : string element name
</pre> <h3>in_element</h3>
<pre> Title   : in_element
 Usage   : if( $eventgenerator-&gt;in_element($element) ) {}
 Function: Test if we are in a particular element
           This is different than 'in' because within can be tested
           for a whole block.
 Returns : boolean
 Args    : string element name
</pre> <h3>start_document</h3>
<pre> Title   : start_document
 Usage   : $eventgenerator-&gt;start_document
 Function: Handles a start document event
 Returns : none
 Args    : none
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Usage   : $eventgenerator-&gt;end_document
 Function: Handles an end document event
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>idlength</h3>
<pre> Title   : idlength
 Usage   : $obj-&gt;idlength($newval)
 Function: Internal storage of the length of the ID desc
           in the HSP alignment blocks.  Defaults to
           $IDLENGTH class variable value
 Returns : value of idlength
 Args    : newvalue (optional)
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : my $count = $searchio-&gt;result_count
 Function: Returns the number of results we have processed
 Returns : integer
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
<p>To test against the unoptimized version, remove the parentheses from around the third term in the ternary &quot; ? : &quot; operator and add two calls to $self-&gt;<b>_eventHandler()</b>.</p> <h3>_processHits</h3>
<pre> Title   : _processHits
 Usage   : Private method. For internal use only.
 Function: Process/report any hits/hsps we saw in the top table, not in alignments.
 Returns : nothing.
 Args    : array of hits to process.
</pre>
