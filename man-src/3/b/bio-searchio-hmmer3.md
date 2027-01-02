---
title: "Bio::SearchIO::hmmer3(3)"
name: "bio-searchio-hmmer3"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-searchio-hmmer3/"
description: "Bio::SearchIO::hmmer3"
---

<p>Bio::SearchIO::hmmer3</p> <h2>SYNOPSIS</h2>
<pre><code>use Bio::SearchIO;
my $searchio = Bio::SearchIO-&gt;new(
-format =&gt; 'hmmer',
-version =&gt; 3,
-file =&gt; 'hmmsearch.out' );
my $result = $searchio-&gt;next_result; my $hit = $result-&gt;next_hit; print $hit-&gt;name, $hit-&gt;description, $hit-&gt;significance,
$hit-&gt;score, "\n";
my $hsp = $hit-&gt;next_hsp; print $hsp-&gt;start('hit'), $hsp-&gt;end('hit'), $hsp-&gt;start('query'),
$hsp-&gt;end('query'), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>Code to parse output from hmmsearch, hmmscan, phmmer and nhmmer, compatible with both version 2 and version 3 of the HMMER package from &lt;http://hmmer.org&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p>bioperl-l@bioperl.org</p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Thomas Sharpton</h2>
<p>Email thomas.sharpton@gmail.com</p>
<p>Describe contact details here</p> <h2>CONTRIBUTORS</h2>
<p>Additional contributors names and emails here</p>
<p>briano at bioteam.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $hit = $searchio-&gt;next_result;
 Function: Returns the next Result from a search
 Returns : Bio::Search::Result::ResultI object
 Args    : none
</pre> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   : $eventgenerator-&gt;start_element
 Function: Handles a start event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>end_element</h3>
<pre> Title   : end_element
 Usage   : $eventgeneartor-&gt;end_element
 Function: Handles and end element event
 Returns : none
 Args    : hashref with at least 2 keys 'Data' and 'Name'
</pre> <h3>element</h3>
<pre> Title   : element
 Usage   : $eventhandler-&gt;element({'Name' =&gt; $name, 'Data' =&gt; $str});
 Function: Convenience method that calls start_element, characters, end_element
 Returns : none
 Args    : Hash ref with the keys 'Name' and 'Data'
</pre> <h3>get_from_element</h3>
<pre> Title   : get_from_element
 Usage   : $self-&gt;get_from_element('HSP-hit_start');
 Function: Convenience method to retrieve data from '_values' hash
 Returns : string
 Args    : key
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : $eventgenerator-&gt;characters($str)
 Function: Send a character events
 Returns : none
 Args    : string
</pre> <h3>within_element</h3>
<pre> Title   : within_element
 Usage   : if( $eventgenerator-&gt;within_element( $element ) ) {}
 Function: Test if we are within a particular element
           This is different than 'in' because within can be tested for
           a whole block
 Returns : boolean
 Args    : string element name
</pre> <h3>in_element</h3>
<pre> Title   : in_element
 Usage   : if( $eventgenerator-&gt;in_element( $element ) ) {}
 Function: Test if we are in a particular element
           This is different than 'within' because 'in' only
           tests its immediate parent
 Returns : boolean
 Args    : string element name
</pre> <h3>start_document</h3>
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
</pre> <h3>result_count</h3>
<pre> Title   : result_count
 Usage   : my $count = $searchio-&gt;result_count
 Function: Returns the number of results processed
 Returns : integer
 Args    : none
</pre>
