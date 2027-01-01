---
title: "Bio::Tools::Match(3)"
name: "bio-tools-match"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-match/"
description: "Bio::Tools::Match – Parses output from Transfac's match(TM)"
---

<p>Bio::Tools::Match – Parses output from Transfac's match(TM)</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Bio::Tools::Match;
  my $parser = Bio::Tools::Match-&gt;new(-file =&gt; "match.out");
  
  while (my $feat = $parser-&gt;next_result) {
    my $start = $feat-&gt;start;
    my $end = $feat-&gt;end;
    my $core_score = $feat-&gt;score;
    my $matrix_score = ($feat-&gt;annotation-&gt;get_Annotations('matrix_score'))[0]-&gt;value;
    my $matrix_id = ($feat-&gt;annotation-&gt;get_Annotations('matrix_id'))[0]-&gt;value;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to parse the output from Transfac's match(TM) program. It doesn't support the histogram output of match.</p>
<p>Each result is a Bio::SeqFeature::Annotated representing a single matrix match.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Match-&gt;new();
 Function: Builds a new Bio::Tools::Match object
 Returns : Bio::Tools::Match
 Args    : -file (or -fh) should contain the contents of a standard match output
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : $result = $obj-&gt;next_result();
 Function: Returns the next result available from the input, or undef if there
           are no more results.
 Returns : Bio::SeqFeature::Annotated object. Features are annotated with tags
           for 'matrix_score', 'matrix_id' and a 'predicted' tag.
 Args    : none
</pre>
