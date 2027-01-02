---
title: "Pod::Elemental::Element::Nested(3)"
name: "pod-elemental-element-nested"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-element-nested/"
description: "Pod::Elemental::Element::Nested – an element that is a command and a node"
---

<p>Pod::Elemental::Element::Nested – an element that is a command and a node</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>A Nested element is a Generic::Command element that is also a node.</p>
<p>It's used by the nester transformer to produce commands with children, to make documents seem more structured for easy manipulation.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>WARNING</h2>
<p>This class is somewhat sketchy and may be refactored somewhat in the future, specifically to refactor its similarities to Pod::Elemental::Element::Pod5::Region.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
