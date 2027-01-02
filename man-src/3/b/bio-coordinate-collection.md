---
title: "Bio::Coordinate::Collection(3)"
name: "bio-coordinate-collection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-collection/"
description: "Bio::Coordinate::Collection – Noncontinuous match between two coordinate sets."
---

<p>Bio::Coordinate::Collection – Noncontinuous match between two coordinate sets.</p> <h2>VERSION</h2>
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
<p>Generic, context neutral mapper to provide coordinate transforms between two <b>disjoint</b> coordinate systems. It brings into Bioperl the functionality from Ewan Birney's Bio::EnsEMBL::Mapper ported into current bioperl.</p>
<p>This class is aimed for representing mapping between whole chromosomes and contigs, or between contigs and clones, or between sequencing reads and assembly. The submaps are automatically sorted, so they can be added in any order.</p>
<p>To map coordinates to the other direction, you have to <b>swap()</b> the collection. Keeping track of the direction and ID restrictions are left to the calling code.</p> <h2>ATTRIBUTES</h2> <h3>mappers</h3>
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
 Returns : list of mappers
 Args    : none
</pre> <h3>mapper_count</h3>
<pre> Title   : mapper_count
 Usage   : my $count = $collection-&gt;mapper_count;
 Function: Get the count of the number of mappers stored
           in this collection
 Example :
 Returns : integer
 Args    : none
</pre> <h2>METHODS</h2> <h3>new</h3> <h3>add_mapper</h3>
<pre> Title   : add_mapper
 Usage   : $obj-&gt;add_mapper($mapper)
 Function: Pushes one Bio::Coordinate::MapperI into the list of mappers.
           Sets _is_sorted() to false.
 Example :
 Returns : 1 when succeeds, 0 for failure.
 Args    : mapper object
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
</pre> <h3>map</h3>
<pre> Title   : map
 Usage   : $newpos = $obj-&gt;map($pos);
 Function: Map the location from the input coordinate system
           to a new value in the output coordinate system.
 Example :
 Returns : new value in the output coordinate system
 Args    : integer
</pre> <h3>sort</h3>
<pre> Title   : sort
 Usage   : $obj-&gt;sort;
 Function: Sort function so that all mappings are sorted by
           input coordinate start
 Example :
 Returns : 1
 Args    :
</pre> <h2>INTERNAL METHODS</h2> <h3>_map</h3>
<pre> Title   : _map
 Usage   : $newpos = $obj-&gt;_map($simpleloc);
 Function: Internal method that does the actual mapping. Called multiple times
           by map() if the location  to be mapped is a split location
 Example :
 Returns : new location in the output coordinate system or undef
 Args    : Bio::Location::Simple
</pre> <h3>_is_sorted</h3>
<pre> Title   : _is_sorted
 Usage   : $newpos = $obj-&gt;_is_sorted;
 Function: toggle for whether the (internal) coordinate mapper data are sorted
 Example :
 Returns : boolean
 Args    : boolean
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
