---
title: "Pod::Abstract::Filter::find(3)"
name: "pod-abstract-filter-find"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-filter-find/"
description: "Pod::Abstract::Filter::find – Find specific nodes that contain a string."
---

<p>Pod::Abstract::Filter::find – Find specific nodes that contain a string.</p> <h2>DESCRIPTION</h2>
<p>The intention of this filter is to allow a reduction of large Pod documents to find a specific function or method. You call &quot;paf find -f=function YourModule&quot;, and you get a small subset of nodes matching &quot;function&quot;.</p>
<p>For this to work, there has to be some assumptions about Pod structure. I am presuming that find is not useful if it returns anything higher than a head2, so as long as your module wraps function doco in a head2, head3, head4 or list item, we're fine. If you use head1 then it won't be useful.</p>
<p>In order to be useful as an end user tool, head1 nodes (...) are added between the found nodes. This stops perldoc from dying with no documentation. These can be easily stripped using: &quot;$pa-&gt;select('/head1')&quot;, then hoist and detach, or reparent to other Node types.</p>
<p>A good example of this working as intended is:</p>

<pre> paf find select Pod::Abstract::Node
</pre> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
