---
title: "Bio::Coordinate(3)"
name: "bio-coordinate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate/"
description: "Bio::Coordinate – Modules for working with biological coordinates"
---

<p>Bio::Coordinate – Modules for working with biological coordinates</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  # create Bio::Coordinate::Pairs or other Bio::Coordinate::MapperIs somehow
  $pair1; $pair2;
  # add them into a Collection
  $collection = Bio::Coordinate::Collection-&gt;new;
  $collection-&gt;add_mapper($pair1);
  $collection-&gt;add_mapper($pair2);
  # create a position and map it
  $pos = Bio::Location::Simple-&gt;new (-start =&gt; 5, -end =&gt; 9 );
  $res = $collection-&gt;map($pos);
  $res-&gt;match-&gt;start == 1;
  $res-&gt;match-&gt;end == 5;
  # if mapping is many to one (*&gt;1) or many-to-many (*&gt;*)
  # you have to give seq_id not get unrelevant entries
  $pos = Bio::Location::Simple-&gt;new
      (-start =&gt; 5, -end =&gt; 9 -seq_id=&gt;'clone1');</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Coordinate classes are used for working with various biological coordinate systems. See Bio::Coordinate::Collection and Bio::Collection::Pair for examples.</p> <h2>FEEDBACK</h2> <h3>Mailing lists</h3>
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
