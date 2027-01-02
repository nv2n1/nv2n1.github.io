---
title: "Bio::Coordinate::MapperI(3)"
name: "bio-coordinate-mapperi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-mapperi/"
description: "Bio::Coordinate::MapperI – Interface describing coordinate mappers."
---

<p>Bio::Coordinate::MapperI – Interface describing coordinate mappers.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  # not to be used directly</code></pre><h2>DESCRIPTION</h2>
<p>MapperI defines methods for classes capable for mapping locations between coordinate systems.</p> <h2>METHODS</h2> <h3>in</h3>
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
 Function: Swap the direction of mapping: input &lt;-&gt; output)
 Example :
 Returns : 1
 Args    :
</pre> <h3>test</h3>
<pre> Title   : test
 Usage   : $obj-&gt;test;
 Function: test that both components are of same length
 Example :
 Returns : ( 1 | undef )
 Args    :
</pre> <h3>map</h3>
<pre> Title   : map
 Usage   : $newpos = $obj-&gt;map($loc);
 Function: Map the location from the input coordinate system
           to a new value in the output coordinate system.
 Example :
 Returns : new value in the output coordiante system
 Args    : Bio::LocationI
</pre> <h3>return_match</h3>
<pre> Title   : return_match
 Usage   : $obj-&gt;return_match(1);
 Function: A flag to turn on the simplified mode of
           returning only one joined Match object or undef
 Example :
 Returns : boolean
 Args    : boolean (optional)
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
