---
title: "Pod::Elemental::Element::Pod5::Nonpod(3)"
name: "pod-elemental-element-pod5-nonpod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-element-pod5-nonpod/"
description: "Pod::Elemental::Element::Pod5::Nonpod – a non-pod element in a Pod document"
---

<p>Pod::Elemental::Element::Pod5::Nonpod – a non-pod element in a Pod document</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>A Pod5::Nonpod element represents a hunk of non-Pod content found in a Pod document tree. It is equivalent to a Generic::Nonpod element, with the following differences:</p>
<ul> <li>it includes Pod::Elemental::Autoblank</li> <li>when producing a pod string, it wraps the non-pod content in =cut/=pod</li>
</ul> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
