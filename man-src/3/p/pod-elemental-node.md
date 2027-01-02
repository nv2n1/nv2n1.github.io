---
title: "Pod::Elemental::Node(3)"
name: "pod-elemental-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-node/"
description: "Pod::Elemental::Node – a thing with Pod::Elemental::Nodes as children"
---

<p>Pod::Elemental::Node – a thing with Pod::Elemental::Nodes as children</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>Classes that include Pod::Elemental::Node represent collections of child Pod::Elemental::Paragraphs. This includes Pod documents, Pod5 regions, and nested Pod elements produced by the Gatherer transformer.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>children</h3>
<p>This attribute is an arrayref of Pod::Elemental::Node-performing objects, and represents elements contained by an object.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
