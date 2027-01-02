---
title: "Bread::Board::Traversable(3)"
name: "bread-board-traversable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-traversable/"
description: "Bread::Board::Traversable – role for traversing a container service tree"
---

<p>Bread::Board::Traversable – role for traversing a container service tree</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  my $service = $container-&gt;fetch('/some/service/path');
  my $root = $service-&gt;get_root_container;</code></pre><h2>DESCRIPTION</h2>
<p>This role provides the basic functionality to traverse a container / service tree. Instances of classes consuming this role will get a parent-child relationship between them.</p> <h2>ATTRIBUTES</h2> <h3>&quot;parent&quot;</h3>
<p>Weak ref to another Bread::Board::Traversable object, read/write accessor (although you should probably not change this value directly in normal code).</p> <h2>METHODS</h2> <h3>&quot;has_parent&quot;</h3>
<p>Predicate for the &quot;parent&quot; attribute, true if a parent has been set.</p> <h3>&quot;detach_from_parent&quot;</h3>
<p>Clearer for the &quot;parent&quot; attribute, you should probably not call this method in normal code.</p> <h3>&quot;get_root_container&quot;</h3>
<p>Returns the farthest ancestor of the invocant, i.e. the top-most container this object is a part of.</p> <h3>&quot;fetch&quot;</h3>
<pre>  my $service = $this-&gt;fetch('/absolute/path');
  my $service = $this-&gt;fetch('relative/path');
  my $service = $this-&gt;fetch('../relative/path');
</pre>
<p>Given a (relative or absolute) path to a service or container, this method walks the tree and returns the Bread::Board::Service or Bread::Board::Container instance for that path. Dies if no object can be found for the given path.</p>
<p>Aliases are resolved in this call, by calling &quot;aliased_from&quot; until we get an actual service.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
