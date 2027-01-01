---
title: "Algorithm::Dependency::Ordered(3)"
name: "algorithm-dependency-ordered"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-dependency-ordered/"
description: "Algorithm::Dependency::Ordered – Implements an ordered dependency hierarchy"
---

<p>Algorithm::Dependency::Ordered – Implements an ordered dependency hierarchy</p> <h2>VERSION</h2>
<p>version 1.112</p> <h2>DESCRIPTION</h2>
<p>Algorithm::Dependency::Ordered implements the most common variety of Algorithm::Dependency, the one in which the dependencies of an item must be acted upon before the item itself can be acted upon.</p>
<p>In use and semantics, this should be used in exactly the same way as for the main parent class. Please note that the output of the &quot;depends&quot; method is NOT changed, as the order of the depends is not assumed to be important. Only the output of the &quot;schedule&quot; method is modified to ensure the correct order.</p>
<p>For API details, see Algorithm::Dependency.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Dependency</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Algorithm-Dependency&gt; (or bug-Algorithm-Dependency@rt.cpan.org &lt;mailto:bug-Algorithm-Dependency@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
