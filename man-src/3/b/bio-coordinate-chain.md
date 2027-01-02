---
title: "Bio::Coordinate::Chain(3)"
name: "bio-coordinate-chain"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-chain/"
description: "Bio::Coordinate::Chain – Mapping locations through a chain of coordinate mappers."
---

<p>Bio::Coordinate::Chain – Mapping locations through a chain of coordinate mappers.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  # create Bio::Coordinate::Pairs, or any MapperIs, somehow
  $pair1; $pair2;
  # add them into a Chain
  $collection = Bio::Coordinate::Chain-&gt;new;
  $collection-&gt;add_mapper($pair1);
  $collection-&gt;add_mapper($pair2);
  # create a position and map it
  $pos = Bio::Location::Simple-&gt;new (-start =&gt; 5, -end =&gt; 9 );
  $match = $collection-&gt;map($pos);
  if ($match) {
      sprintf "Matches at %d-%d\n", $match-&gt;start, $match-&gt;end,
  } else {
      print "No match\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class assumes that you have built several mappers and want to link them together so that output from the previous mapper is the next mappers input. This way you can build arbitrarily complex mappers from simpler components.</p>
<p>Note that Chain does not do any sanity checking on its mappers. You are solely responsible that input and output coordinate systems, direction of mapping and parameters internal to mappers make sense when chained together.</p>
<p>To put it bluntly, the present class is just a glorified foreach loop over an array of mappers calling the map method.</p>
<p>It would be neat to an internal function that would generate a new single step mapper from those included in the chain. It should speed things up considerably. Any volunteers?</p> <h2>METHODS</h2> <h3>map</h3>
<pre> Title   : map
 Usage   : $newpos = $obj-&gt;map($pos);
 Function: Map the location through all the mappers in the chain.
 Example :
 Returns : new Location in the output coordiante system
 Args    : a Bio::Location::Simple object
</pre> <h3>sort</h3>
<p>You do not really want to sort your chain, do you! This function does nothing other than a warning.</p> <h3>Inherited methods</h3> <h3>add_mapper</h3>
<pre> Title   : add_mapper
 Usage   : $obj-&gt;add_mapper($mapper)
 Function: Pushes one Bio::Coodinate::MapperI into the list of mappers.
           Sets _is_sorted() to false.
 Example :
 Returns : 1 when succeeds, 0 for failure.
 Args    : mapper object
</pre> <h3>mappers</h3>
<pre> Title   : mappers
 Usage   : $obj-&gt;mappers();
 Function: Returns or sets a list of mappers.
 Example :
 Returns : array of mappers
 Args    : array of mappers
</pre> <h3>each_mapper</h3>
<pre> Title   : each_mapper
 Usage   : $obj-&gt;each_mapper();
 Function: Returns a list of mappers.
 Example :
 Returns : array of mappers
 Args    : none
</pre> <h3>swap</h3>
<pre> Title   : swap
 Usage   : $obj-&gt;swap;
 Function: Swap the direction of mapping;input &lt;-&gt; output
 Example :
 Returns : 1
 Args    :
</pre> <h3>test</h3>
<pre> Title   : test
 Usage   : $obj-&gt;test;
 Function: test that both components of all pairs are of the same length.
           Ran automatically.
 Example :
 Returns : boolean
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
<p>This software is available under the same terms as the perl 5 programming language system itself.</p> <h2>CONTRIBUTOR</h2>
<p>Ewan Birney &lt;birney@ebi.ac.uk&gt;</p>
