---
title: "Bio::Coordinate::Graph(3)"
name: "bio-coordinate-graph"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-coordinate-graph/"
description: "Bio::Coordinate::Graph – Finds shortest path between nodes in a graph."
---

<p>Bio::Coordinate::Graph – Finds shortest path between nodes in a graph.</p> <h2>VERSION</h2>
<p>version 1.007001</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a hash of hashes representing the graph. E.g.:
  my $hash= {
             '1' =&gt; {
                     '2' =&gt; 1
                    },
             '2' =&gt; {
                     '4' =&gt; 1,
                     '3' =&gt; 1
                    },
             '3' =&gt; undef,
             '4' =&gt; {
                     '5' =&gt; 1
                    },
             '5' =&gt; undef
            };
  # create the object;
  my $graph = Bio::Coordinate::Graph-&gt;new(-graph =&gt; $hash);
  # find the shortest path between two nodes
  my $a = 1;
  my $b = 6;
  my @path = $graph-&gt;shortest_paths($a);
  print join (", ", @path), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class calculates the shortest path between input and output coordinate systems in a graph that defines the relationships between them. This class is primarely designed to analyze gene-related coordinate systems. See Bio::Coordinate::GeneMapper.</p>
<p>Note that this module can not be used to manage graphs.</p>
<p>Technically the graph implemented here is known as Directed Acyclic Graph (DAG). DAG is composed of vertices (nodes) and edges (with optional weights) linking them. Nodes of the graph are the coordinate systems in gene mapper.</p>
<p>The shortest path is found using the Dijkstra's algorithm. This algorithm is fast and greedy and requires all weights to be positive. All weights in the gene coordinate system graph are currently equal (1) making the graph unweighted. That makes the use of Dijkstra's algorithm an overkill. A simpler and faster breadth-first would be enough. Luckily the difference for small graphs is not significant and the implementation is capable of taking weights into account if needed at some later time.</p> <h3>Input format</h3>
<p>The graph needs to be primed using a hash of hashes where there is a key for each node. The second keys are the names of the downstream neighboring nodes and values are the weights for reaching them. Here is part of the gene coordiante system graph:</p>

<pre>    $hash = {
             '6' =&gt; undef,
             '3' =&gt; {
                     '6' =&gt; 1
                    },
             '2' =&gt; {
                     '6' =&gt; 1,
                     '4' =&gt; 1,
                     '3' =&gt; 1
                    },
             '1' =&gt; {
                     '2' =&gt; 1
                    },
             '4' =&gt; {
                     '5' =&gt; 1
                    },
             '5' =&gt; undef
            };
</pre>
<p>Note that the names need to be positive integers. Root should be '1' and directness of the graph is taken advantage of to speed calculations by assuming that downsream nodes always have larger number as name.</p>
<p>An alternative (shorter) way of describing input is to use hash of arrays. See Bio::Coordinate::Graph::hash_of_arrays.</p> <h2>METHODS</h2> <h3>new</h3> <h3>graph</h3>
<pre> Title   : graph
 Usage   : $obj-&gt;graph($my_graph)
 Function: Read/write method for the graph structure
 Example :
 Returns : hash of hashes grah structure
 Args    : reference to a hash of hashes
</pre> <h3>hash_of_arrays</h3>
<pre> Title   : hash_of_arrays
 Usage   : $obj-&gt;hash_of_array(%hasharray)
 Function: An alternative method to read in the graph structure.
           Hash arrays are easier to type. This method converts
           arrays into hashes and assigns equal values &quot;1&quot; to
           weights.
 Example : Here is an example of simple structure containing a graph.
           my $DAG = {
                      6  =&gt; [],
                      5  =&gt; [],
                      4  =&gt; [5],
                      3  =&gt; [6],
                      2  =&gt; [3, 4, 6],
                      1  =&gt; [2]
                     };
 Returns : hash of hashes graph structure
 Args    : reference to a hash of arrays
</pre> <h3>shortest_path</h3>
<pre> Title   : shortest_path
 Usage   : $obj-&gt;shortest_path($a, $b);
 Function: Method for retrieving the shortest path between nodes.
           If the start node remains the same, the method is sometimes
           able to use cached results, otherwise it will recalculate
           the paths.
 Example :
 Returns : array of node names, only the start node name if no path
 Args    : name of the start node
         : name of the end node
</pre> <h3>dijkstra</h3>
<pre> Title   : dijkstra
 Usage   : $graph-&gt;dijkstra(1);
 Function: Implements Dijkstra's algorithm.
           Returns or sets a list of mappers. The returned path
           description is always directed down from the root.
           Called from shortest_path().
 Example :
 Returns : Reference to a hash of hashes representing a linked list
           which contains shortest path down to all nodes from the start
           node. E.g.:
            $res = {
                      '2' =&gt; {
                               'prev' =&gt; '1',
                               'dist' =&gt; 1
                             },
                      '1' =&gt; {
                               'prev' =&gt; undef,
                               'dist' =&gt; 0
                             },
                    };
 Args    : name of the start node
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
