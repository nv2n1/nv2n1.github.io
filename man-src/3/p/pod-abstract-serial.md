---
title: "Pod::Abstract::Serial(3)"
name: "pod-abstract-serial"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-serial/"
description: "Pod::Abstract::Serial – generate a global sequence of serial numbers."
---

<p>Pod::Abstract::Serial – generate a global sequence of serial numbers.</p> <h2>DESCRIPTION</h2>
<p>Used to number Pod::Abstract::Node elements for identification.</p> <h2>BUGS</h2>
<p>This will cause problems with Pod::Abstract documents frozen to disk using Data::Dumper etc, unless &quot;set&quot; is used to bump the number above the highest number read.</p>
<p>Or just serialise your document with &quot;$node-&gt;pod&quot; instead!</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
