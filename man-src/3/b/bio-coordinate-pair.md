---
title: "Bio::Coordinate::Pair(3)"
name: "bio-coordinate-pair"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-pair/"
description: "Bio::Coordinate::Pair – Continuous match between two coordinate sets."
---

<p>Bio::Coordinate::Pair – Continuous match between two coordinate sets.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Location::Simple;
  use Bio::Coordinate::Pair;
  my $match1 = Bio::Location::Simple-&gt;new
      (-seq_id =&gt; 'propeptide', -start =&gt; 21, -end =&gt; 40, -strand=&gt;1 );
  my $match2 = Bio::Location::Simple-&gt;new
      (-seq_id =&gt; 'peptide', -start =&gt; 1, -end =&gt; 20, -strand=&gt;1 );
  my $pair = Bio::Coordinate::Pair-&gt;new(-in =&gt; $match1,
                                        -out =&gt; $match2
                                        );
  # location to match
  $pos = Bio::Location::Simple-&gt;new
      (-start =&gt; 25, -end =&gt; 25, -strand=&gt; -1 );
  # results are in a Bio::Coordinate::Result
  # they can be Matches and Gaps; are  Bio::LocationIs
  $res = $pair-&gt;map($pos);
  $res-&gt;isa('Bio::Coordinate::Result');
  $res-&gt;each_match == 1;
  $res-&gt;each_gap == 0;
  $res-&gt;each_Location == 1;
  $res-&gt;match-&gt;start == 5;
  $res-&gt;match-&gt;end == 5;
  $res-&gt;match-&gt;strand == -1;
  $res-&gt;match-&gt;seq_id eq 'peptide';</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a one continuous match between two coordinate systems represented by Bio::Location::Simple objects. The relationship is directed and reversible. It implements methods to ensure internal consistency, and map continuous and split locations from one coordinate system to another.</p>
<p>The <b>map()</b> method returns Bio::Coordinate::Results with Bio::Coordinate::Result::Gaps. The calling code have to deal (process or ignore) them.</p> <h2>METHODS</h2> <h3>new</h3> <h3>in</h3>
<pre> Title   : in
 Usage   : $obj-&gt;in('peptide');
 Function: Set and read the input coordinate system.
 Example :
 Returns : value of input system
 Args    : new value (optional), Bio::LocationI
</pre> <h3>out</h3>
<pre> Title   : out
 Usage   : $obj-&gt;out('peptide');
 Function: Set and read the output coordinate system.
 Example :
 Returns : value of output system
 Args    : new value (optional), Bio::LocationI
</pre> <h3>swap</h3>
<pre> Title   : swap
 Usage   : $obj-&gt;swap;
 Function: Swap the direction of mapping; input &lt;-&gt; output
 Example :
 Returns : 1
 Args    :
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $obj-&gt;strand;
 Function: Get strand value for the pair
 Example :
 Returns : ( 1 | 0 | -1 )
 Args    :
</pre> <h3>test</h3>
<pre> Title   : test
 Usage   : $obj-&gt;test;
 Function: test that both components are of the same length
 Example :
 Returns : ( 1 | undef )
 Args    :
</pre> <h3>map</h3>
<pre> Title   : map
 Usage   : $newpos = $obj-&gt;map($pos);
 Function: Map the location from the input coordinate system
           to a new value in the output coordinate system.
 Example :
 Returns : new Bio::LocationI in the output coordinate system or undef
 Args    : Bio::LocationI object
</pre> <h2>INTERNAL METHODS</h2> <h3>_map</h3>
<pre> Title   : _map
 Usage   : $newpos = $obj-&gt;_map($simpleloc);
 Function: Internal method that does the actual mapping. Called
           multiple times by map() if the location to be mapped is a
           split location
 Example :
 Returns : new location in the output coordinate system or undef
 Args    : Bio::Location::Simple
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
