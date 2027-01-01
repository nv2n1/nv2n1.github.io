---
title: "Bio::Ontology::SimpleGOEngine::GraphAdaptor(3)"
name: "bio-ontology-simplegoengine-graphadaptor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-ontology-simplegoengine-graphadaptor/"
description: "Bio::Ontology::SimpleGOEngine::GraphAdaptor – Graph adaptor for Bio::Ontology::SimpleGOEngine"
---

<p>Bio::Ontology::SimpleGOEngine::GraphAdaptor – Graph adaptor for Bio::Ontology::SimpleGOEngine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Ontology::SimpleGOEngine::GraphAdaptor;
  my $graph = Bio::Ontology::SimpleGOEngine::GraphAdaptor;</code></pre><h2>DESCRIPTION</h2>
<p>This is an adaptor to simplify use of versions of the standard CPAN Graph module (old is versions 0.2x; new is 0.5x and beyond) within Bio::Ontology::SimpleGOEngine. Prior versions of this module supported Graph version older than 0.5, however we are removing support for these older version post BioPerl 1.6.901. If you absolutely require an old version of Graph, please use an older version of BioPerl.</p>
<p>This module implements only those Graph methods used by SimpleGOEngine. It is far from a complete compatibility layer! It also implements workarounds for certain performance problems in the current versions of Graph v0.5x.</p>
<p>This class provides implementations for the required graph methods using the new version of Graph. In most cases, these are simple pass-throughs</p>
<p>The methods implemented here or in the subclasses are listed below. In all cases, we implemented the Graph v0.5x interface. Consult the Graph v0.5x man page for details.</p>

<pre>  add_vertex
  has_vertex
  add_edge
  has_edge
  vertices
  edges
  edges_at
  predecessors
  successors
  set_vertex_attribute
  get_vertex_attribute
  set_edge_attribute
  get_edge_attribute
  source_vertices
  sink_vertices
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing lists Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Nat Goodman</p>
<p>Email: natg at shore.net</p>
<p>Address:</p>

<pre>  Institute for Systems Biology
  1441 N 34th St
  Seattle, WA 98103-8904
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $graph = Bio::Ontology::SimpleGOEngine::GraphAdaptor-&gt;new()
 Function: Creates a new graph
 Returns : Bio::Ontology::SimpleGOEngine::GraphAdaptor02 or
           Bio::Ontology::SimpleGOEngine::GraphAdaptor05 object,
           depending on which Graph version is available
 Args    : none
</pre> <h3>_graph</h3>
<pre> Title   : _graph
 Usage   : $self-&gt;_graph();
 Function: Internal method to access 'real' graph
 Returns : Graph::Directed object
 Args    : none
</pre> <h3>_vertex_attributes</h3>
<pre> Title   : _vertex_attributes
 Usage   : $self-&gt;vertex_attributes();
 Function: Internal method to access HASH used to store vertex attributes
 Returns : Graph::Directed object
 Args    : none
</pre> <h3>_edge_attributes</h3>
<pre> Title   : _edge_attributes
 Usage   : $self-&gt;edge_attributes();
 Function: Internal method to access HASH used to store edge attributes
 Returns : Graph::Directed object
 Args    : none
</pre> <h3>_vertex2attributes</h3>
<pre> Title   : _vertex2attributes
 Usage   : $value=$graph-&gt;_vertex2attributes($v_-&gt;{ATTRIBUTE};
           $graph-&gt;_vertex2attributes($v)-&gt;{ATTRIBUTE}=$value;
 Function: Internal method to access attributes for a specific vertex
 Returns : HASH
 Args    : none
</pre> <h3>_edge2attributes</h3>
<pre> Title   : _edge2attributes
 Usage   : $value=$graph-&gt;_edge2attributes($u,$v)-&gt;{ATTRIBUTE};
           $graph-&gt;_edge2attributes($u,$v)-&gt;{ATTRIBUTE}=$value;
 Function: Internal method to access HASH used to store edge attributes
 Returns : HASH
 Args    : none
</pre>
