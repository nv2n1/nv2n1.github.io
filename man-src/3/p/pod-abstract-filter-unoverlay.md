---
title: "Pod::Abstract::Filter::unoverlay(3)"
name: "pod-abstract-filter-unoverlay"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-filter-unoverlay/"
description: "Pod::Abstract::Filter::unoverlay – Remove \"overlay\" blocks from a Pod document, as created by the paf overlay command."
---

<p>Pod::Abstract::Filter::unoverlay – Remove &quot;overlay&quot; blocks from a Pod document, as created by the paf overlay command.</p> <h2>METHODS</h2> <h3>new</h3> <h3>filter</h3>
<p>Strips any sections marked &quot;=for overlay&quot; from the listed overlay specification from the target document. This will expunge everything that has been previously overlaid or marked for overlay from the specified documents.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
