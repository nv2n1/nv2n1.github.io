---
title: "Graph::Nauty(3)"
name: "graph-nauty"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-nauty/"
description: "Graph::Nauty – Perl bindings for Nauty"
---

<p>Graph::Nauty – Perl bindings for Nauty</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph::Nauty qw(
      are_isomorphic
      automorphism_group_size
      canonical_order
      orbits
  );
  use Graph::Undirected;
  my $A = Graph::Undirected-&gt;new;
  my $B = Graph::Undirected-&gt;new;
  # Create graphs here
  # Get the size of the automorphism group:
  print automorphism_group_size( $A );
  # Get automorphism group orbits:
  print orbits( $A );
  # Check whether two graphs are isomorphs:
  print are_isomorphic( $A, $B );
  # Get canonical order of vertices:
  print canonical_order( $A );</code></pre><h2>DESCRIPTION</h2>
<p>Graph::Nauty provides an interface to Nauty, a set of procedures for determining the automorphism group of a vertex-coloured graph, and for testing graphs for isomorphism.</p>
<p>Currently Graph::Nauty only supports Graph::Undirected, that is, it does not handle directed graphs. Both colored vertices and edges are accounted for when determining equivalence classes.</p> <h3>Vertex color</h3>
<p>As Graph supports any data types as graph vertices, not much can be inferred about them automatically. For now, Graph::Nauty by default stringifies every vertex (using Perl &quot;&quot; operator) and splits them into equivalence classes. If different behavior is needed, a custom anonymous subroutine can be passed inside an option hash:</p>

<pre>  print orbits( $A, sub { return length $_[0] } );
</pre>
<p>Subroutine gets a vertex as its 0th parameter, and is expected to return a string, or anything stringifiable.</p>
<p>In subroutines where the order of returned vertices is important, a second anonymous subroutine can be passed to order vertices inside each of the equivalence classes:</p>

<pre>  print orbits( $A, sub { return length $_[0] }, sub { return &quot;$_[0]&quot; } );
</pre>
<p>If an ordering subroutine is not given, stringification (Perl &quot;&quot; operator) is used by default.</p> <h3>Edge color</h3>
<p>Edge colors are generated from Graph edge attributes. Complete hash of each edge's attributes is stringified (deterministically) and used to divide edges into equivalence classes.</p> <h3>Working storage size</h3>
<p>Nauty needs working storage, which it does not allocate by itself. Graph::Nauty follows the advice of the Nauty user guide by allocating the recommended amount of memory, but for certain graphs this might not be enough, still. To control that, $Graph::Nauty::worksize could be used to set the size of memory in the units of Nauty's &quot;setword&quot;.</p> <h2>INSTALLING</h2>
<p>Building and installing Graph::Nauty from source requires shared library and C headers for Nauty, which can be downloaded from &lt;https://users.cecs.anu.edu.au/~bdm/nauty/&gt;. Both the library and C headers have to be installed to locations visible by Perl's C compiler.</p> <h2>SEE ALSO</h2>
<p>For the description of Nauty refer to &lt;http://pallini.di.uniroma1.it&gt;.</p> <h2>AUTHOR</h2>
<p>Andrius Merkys, &lt;mailto:merkys@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2020 by Andrius Merkys</p>
<p>Graph::Nauty is distributed under the BSD-3-Clause license.</p>
