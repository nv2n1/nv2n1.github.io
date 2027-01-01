---
title: "Bio::TreeIO::TreeEventBuilder(3)"
name: "bio-treeio-treeeventbuilder"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-treeeventbuilder/"
description: "Bio::TreeIO::TreeEventBuilder – Build Bio::Tree::Tree's and Bio::Tree::Node's from Events"
---

<p>Bio::TreeIO::TreeEventBuilder – Build Bio::Tree::Tree's and <br/> Bio::Tree::Node's from Events</p> <h2>SYNOPSIS</h2>
<pre><code># internal use only</code></pre><h2>DESCRIPTION</h2>
<p>This object will take events and build a Bio::Tree::TreeI compliant object makde up of Bio::Tree::NodeI objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::TreeIO::TreeEventBuilder-&gt;new();
 Function: Builds a new Bio::TreeIO::TreeEventBuilder object 
 Returns : Bio::TreeIO::TreeEventBuilder
 Args    :
</pre> <h3>treetype</h3>
<pre> Title   : treetype
 Usage   : $obj-&gt;treetype($newval)
 Function: 
 Returns : value of treetype
 Args    : newvalue (optional)
</pre> <h3>nodetype</h3>
<pre> Title   : nodetype
 Usage   : $obj-&gt;nodetype($newval)
 Function: 
 Returns : value of nodetype
 Args    : newvalue (optional)
</pre> <h3>SAX methods</h3> <h3>start_document</h3>
<pre> Title   : start_document
 Usage   : $handler-&gt;start_document
 Function: Begins a Tree event cycle
 Returns : none 
 Args    : none
</pre> <h3>end_document</h3>
<pre> Title   : end_document
 Usage   : my @trees = $parser-&gt;end_document
 Function: Finishes a Phylogeny cycle
 Returns : An array  Bio::Tree::TreeI
 Args    : none
</pre> <h3>start_element</h3>
<pre> Title   : start_element
 Usage   :
 Function:
 Example :
 Returns : 
 Args    : $data =&gt; hashref with key 'Name'
</pre> <h3>end_element</h3>
<pre> Title   : end_element
 Usage   : 
 Function:
 Returns : none
 Args    : $data =&gt; hashref with key 'Name'
</pre> <h3>in_element</h3>
<pre> Title   : in_element
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>within_element</h3>
<pre> Title   : within_element
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>characters</h3>
<pre> Title   : characters
 Usage   : $handler-&gt;characters($text);
 Function: Processes characters 
 Returns : none
 Args    : text string
</pre>
