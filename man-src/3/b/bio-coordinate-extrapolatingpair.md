---
title: "Bio::Coordinate::ExtrapolatingPair(3)"
name: "bio-coordinate-extrapolatingpair"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-extrapolatingpair/"
description: "Bio::Coordinate::ExtrapolatingPair – Continuous match between two coordinate sets."
---

<p>Bio::Coordinate::ExtrapolatingPair – Continuous match between two coordinate sets.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Location::Simple;
  use Bio::Coordinate::ExtrapolatingPair;
  $match1 = Bio::Location::Simple-&gt;new
    (-seq_id =&gt; 'propeptide', -start =&gt; 21, -end =&gt; 40, -strand=&gt;1 );
  $match2 = Bio::Location::Simple-&gt;new
    (-seq_id =&gt; 'peptide', -start =&gt; 1, -end =&gt; 20, -strand=&gt;1 );
  $pair = Bio::Coordinate::ExtrapolatingPair-&gt;
    new(-in =&gt; $match1,
        -out =&gt; $match2,
        -strict =&gt; 1
       );
  $pos = Bio::Location::Simple-&gt;new
      (-start =&gt; 40, -end =&gt; 60, -strand=&gt; 1 );
  $res = $pair-&gt;map($pos);
  $res-&gt;start eq 20;
  $res-&gt;end eq 20;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a one continuous match between two coordinate systems represented by Bio::Location::Simple objects. The relationship is directed and reversible. It implements methods to ensure internal consistency, and map continuous and split locations from one coordinate system to another.</p>
<p>This class is an elaboration of Bio::Coordinate::Pair. The map function returns only matches which is the mode needed most of tehtime. By default the matching regions between coordinate systems are boundless, so that you can say e.g. that gene starts from here in the chromosomal coordinate system and extends indefinetely in both directions. If you want to define the matching regions exactly, you can do that and set <b>strict()</b> to true.</p> <h2>METHODS</h2> <h3>new</h3> <h3>strict</h3>
<pre> Title   : strict
 Usage   : $obj-&gt;strict(1);
 Function: Set and read the strictness of the coordinate system.
 Example :
 Returns : value of input system
 Args    : boolean
</pre> <h3>map</h3>
<pre> Title   : map
 Usage   : $newpos = $obj-&gt;map($loc);
 Function: Map the location from the input coordinate system
           to a new value in the output coordinate system.
           In extrapolating coordinate system there is no location zero.
           Locations are...
 Example :
 Returns : new location in the output coordinate system or undef
 Args    : Bio::Location::Simple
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
