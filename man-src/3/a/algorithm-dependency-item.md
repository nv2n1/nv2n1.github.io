---
title: "Algorithm::Dependency::Item(3)"
name: "algorithm-dependency-item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-item/"
description: "Algorithm::Dependency::Item – Implements an item in a dependency hierarchy."
---

<p>Algorithm::Dependency::Item – Implements an item in a dependency hierarchy.</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>DESCRIPTION</h2>
<p>The Algorithm::Dependency::Item class implements a single item within the dependency hierarchy. It's quite simple, usually created from within a source, and not typically created directly. This is provided for those implementing their own source. ( See Algorithm::Dependency::Source for details ).</p> <h2>METHODS</h2> <h3>new $id, @depends</h3>
<p>The &quot;new&quot; constructor takes as its first argument the id ( name ) of the item, and any further arguments are assumed to be the ids of other items that this one depends on.</p>
<p>Returns a new &quot;Algorithm::Dependency::Item&quot; on success, or &quot;undef&quot; on error.</p> <h3>id</h3>
<p>The &quot;id&quot; method returns the id of the item.</p> <h3>depends</h3>
<p>The &quot;depends&quot; method returns, as a list, the names of the other items that this item depends on.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
