---
title: "Attean::TreeRewriter(3)"
name: "attean-treerewriter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-treerewriter/"
description: "Attean::TreeRewriter – Walk and rewrite subtrees"
---

<p>Attean::TreeRewriter – Walk and rewrite subtrees</p> <h2>VERSION</h2>
<p>This document describes Attean::TreeRewriter version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $w = Attean::TreeRewriter-&gt;new();
  my ($rewritten, $tree) = $w-&gt;rewrite($tree, $thunk);
  if ($rewritten) {
        ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::TreeRewriter class walks the nodes of query trees and rewrites sub-trees based on handlers that have been registered prior to rewriting.</p> <h2>ROLES</h2>
<p>None.</p> <h2>METHODS</h2>
<dl> 
<dt>register_pre_handler( \&amp;code )</dt> 
<dd>Register a handler that will be called for each sub-tree during tree rewriting. <p>The function will be called as &quot;&amp;code( $tree, $parent_node, $thunk )&quot; where $thunk is an opaque value passed to &quot;rewrite&quot;.</p> <p>The function must return a list &quot;($handled, $descend, $rewritten)&quot;. $handled is a boolean indicating whether the handler function rewrote the sub-tree, which is returned as $rewritten. The $descend boolean value indicates whether the the tree rewriting should continue downwards in the tree.</p> </dd> 
<dt>&quot;rewrite( $tree, $thunk, \%seen, $parent )&quot;</dt> 
<dd>Rewrites the given $tree using the registered handler functions. $thunk is passed through to each handler function. %seen is currently unused. $parent is passed through to the handler functions as the value of the pseudo-parent tree node for $tree. <p>Returns a list &quot;($handled, $tree)&quot; with $handled indicating whether rewriting was performed, with the corresponding rewritten $tree.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
