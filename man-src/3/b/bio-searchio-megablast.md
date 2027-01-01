---
title: "Bio::SearchIO::megablast(3)"
name: "bio-searchio-megablast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-megablast/"
description: "Bio::SearchIO::megablast – a driver module for Bio::SearchIO to parse megablast reports (format 0)"
---

<p>Bio::SearchIO::megablast – a driver module for Bio::SearchIO to parse megablast reports (format 0)</p> <h2>SYNOPSIS</h2>
<p># do not use this module directly</p><pre><code>  use Bio::SearchIO;
  # for default format output from megablast
  my $in = Bio::SearchIO-&gt;new(-file   =&gt; 'file.mbl',
                             -format =&gt; 'megablast',
                             -report_format =&gt; 0);
  while( my $r = $in-&gt;next_result ) {
    while( my $hit = $r-&gt;next_hit ) {
      while( my $hsp = $hit-&gt;next_hsp ) {
      }
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Beware!</p>
<p>Because of the way megablast report format 0 is coded, realize that score means # gap characters + # mismatches for a HSP.</p>
<p>The docs from NCBI regarding FORMAT 0 # 0: Produce one-line output for each alignment, in the form # # 'subject-id'=='[+-]query-id' (s_off q_off s_end q_end) score # # Here subject(query)-id is a gi number, an accession or some other type of # identifier found in the FASTA definition line of the respective sequence. # # + or - corresponds to same or different strand alignment. # # Score for non-affine gapping parameters means the total number of # differences (mismatches + gap characters). For affine case it is the # actual (raw) score of the alignment.</p>
<p>FORMAT 1 parsing has not been implemented FORMAT 2 parsing should work with the SearchIO 'blast' parser</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::SearchIO::blast-&gt;new();
 Function: Builds a new Bio::SearchIO::blast object
 Returns : Bio::SearchIO::blast
 Args    : -fh/-file =&gt; filehandle/filename to BLAST file
           -format   =&gt; 'blast'
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>report_format</h3>
<pre> Title   : report_format
 Usage   : $obj-&gt;report_format($newval)
 Function: Get/Set the report_format value
 Returns : value of report_format (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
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
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : my $count = $searchio-&gt;result_count
 Function: Returns the number of results we have processed
 Returns : integer
 Args    : none
</pre>
