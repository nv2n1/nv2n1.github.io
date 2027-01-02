---
title: "Bio::Coordinate::Result(3)"
name: "bio-coordinate-result"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-result/"
description: "Bio::Coordinate::Result – Results from coordinate transformation."
---

<p>Bio::Coordinate::Result – Results from coordinate transformation.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Coordinate::Result;
  #get results from a Bio::Coordinate::MapperI
  $matched = $result-&gt;each_match;</code></pre><h2>DESCRIPTION</h2>
<p>The results from Bio::Coordinate::MapperI are kept in an object which itself is a split location, See Bio::Location::Split. The results are either Matches or Gaps. See Bio::Coordinate::Result::Match and Bio::Coordinate::Result::Gap.</p>
<p>If only one Match is returned, there is a convenience method of retrieving it or accessing its methods. Same holds true for a Gap.</p> <h2>ATTRIBUTES</h2> <h3>seq_id</h3>
<pre>  Title   : seq_id
  Usage   : my $seqid = $location-&gt;seq_id();
  Function: Get/Set seq_id that location refers to
            We override this here in order to propagate to all sublocations
            which are not remote (provided this root is not remote either)
  Returns : seq_id
  Args    : [optional] seq_id value to set
</pre> <h3>each_gap</h3>
<pre> Title   : each_gap
 Usage   : $obj-&gt;each_gap();
 Function:
            Returns a list of Bio::Coordianate::Result::Gap objects.
 Returns : list of gaps
 Args    : none
</pre> <h3>each_match</h3>
<pre> Title   : each_match
 Usage   : $obj-&gt;each_match();
 Function:
            Returns a list of Bio::Coordinate::Result::Match objects.
 Returns : list of Matchs
 Args    : none
</pre> <h2>METHODS</h2> <h3>add_location</h3>
<pre> Title   : add_sub_Location
 Usage   : $obj-&gt;add_sub_Location($variant)
 Function:
           Pushes one Bio::LocationI into the list of variants.
 Example :
 Returns : 1 when succeeds
 Args    : Location object
</pre> <h3>add_result</h3>
<pre> Title   : add_result
 Usage   : $obj-&gt;add_result($result)
 Function: Adds the contents of one Bio::Coordinate::Result
 Example :
 Returns : 1 when succeeds
 Args    : Result object
</pre> <h3>match</h3>
<pre> Title   : match
 Usage   : $match_object = $obj-&gt;match(); #or
           $gstart = $obj-&gt;gap-&gt;start;
 Function: Read only method for retrieving or accessing the match object.
 Returns : one Bio::Coordinate::Result::Match
 Args    :
</pre> <h3>gap</h3>
<pre> Title   : gap
 Usage   : $gap_object = $obj-&gt;gap(); #or
           $gstart = $obj-&gt;gap-&gt;start;
 Function: Read only method for retrieving or accessing the gap object.
 Returns : one Bio::Coordinate::Result::Gap
 Args    :
</pre> <h3>purge_gaps</h3>
<pre> Title   : purge_gaps
 Usage   : $gap_count = $obj-&gt;purge_gaps;
 Function: remove all gaps from the Result
 Returns : count of removed gaps
 Args    :
</pre> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list: <i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/%%7Bdist%7D
</pre> <h2>AUTHOR</h2>
<p>Heikki Lehvaslaiho &lt;heikki@bioperl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) by Heikki Lehvaslaiho.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p>
