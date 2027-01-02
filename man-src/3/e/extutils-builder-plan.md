---
title: "ExtUtils::Builder::Plan(3)"
name: "extutils-builder-plan"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-plan/"
description: "ExtUtils::Builder::Plan – An ExtUtils::Builder Plan"
---

<p>ExtUtils::Builder::Plan – An ExtUtils::Builder Plan</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> package Frobnicate;
 sub plan {
     my %nodes = ...;
     return ExtUtils::Builder::Plan-&gt;new(
         nodes =&gt; \%nodes,
     );
 }
 my $plan = Frobnicate-&gt;plan(@args);
 
 # various consumption methods
 $plan-&gt;run('foo');
 say $_-&gt;target for $plan-&gt;nodes;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class describes a process. It contains one or more nodes. This is enough to describe whole building processes, in fact its &quot;run&quot; method is a tiny &quot;make&quot; engine.</p> <h2>ATTRIBUTES</h2> <h3>nodes</h3>
<p>This is the set of all nodes in this plan.</p> <h2>METHODS</h2> <h3>run($target, %options)</h3>
<p>This runs the process. Similar to &quot;make&quot;, it checks for each node if it is necessary to run, and if not skips it. $target may either be a single string or an array ref of strings for the targets to run.</p> <h3>node($target)</h3>
<p>Returns the node for the specified $target.</p> <h3><b>node_names()</b></h3>
<p>Returns the names of all the nodes.</p> <h3>merge($other)</h3>
<p>This merges this plan with another, and returns the new plan. Each entry may only exist on one side of the merge.</p> <h3><b>phonies()</b></h3>
<p>This returns the names of all phony targets.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
