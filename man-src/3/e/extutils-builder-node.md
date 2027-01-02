---
title: "ExtUtils::Builder::Node(3)"
name: "extutils-builder-node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-node/"
description: "ExtUtils::Builder::Node – An ExtUtils::Builder Node"
---

<p>ExtUtils::Builder::Node – An ExtUtils::Builder Node</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> ExtUtils::Builder::Node-&gt;new(
     target       =&gt; $target_name,
     dependencies =&gt; \@dependencies,
     actions      =&gt; \@actions,
 );</code></pre><h2>DESCRIPTION</h2>
<p>A node is the equivalent of a makefile entry. In essence it boils down to its three attributes: &quot;target&quot; (the name of the target), &quot;dependencies&quot;(the names of the dependencies) and &quot;actions&quot;. A Node is a composite action, meaning that in can be executed or serialized as a whole.</p> <h2>ATTRIBUTES</h2> <h3>target</h3>
<p>The target filename of this node.</p> <h3>dependencies</h3>
<p>The (file)names of the dependencies of this node.</p> <h3>actions</h3>
<p>A list of actions for this node.</p> <h3>type</h3>
<p>This must be one of &quot;file&quot; or &quot;phony&quot;. In the latter case the target will not be represented on the filesystem.</p> <h3>phony</h3>
<p><b>Deprecated</b>.</p>
<p>Instead, pass &quot;type =&gt; 'phony'&quot;</p> <h2>METHODS</h2> <h3>mergeable</h3>
<p>This returns true if a node is mergeable, i.e. it's phony and has no actions.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
