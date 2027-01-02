---
title: "Pod::Weaver::Role::Section(3)"
name: "pod-weaver-role-section"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-role-section/"
description: "Pod::Weaver::Role::Section – a plugin that will get a section into a woven document"
---

<p>Pod::Weaver::Role::Section – a plugin that will get a section into a woven document</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>IMPLEMENTING</h2>
<p>This role is used by plugins that will append sections to the output document. They must provide a method, &quot;weave_section&quot; which will be invoked like this:</p>

<pre>  $section_plugin-&gt;weave_section($output_document, \%input);
</pre>
<p>They are expected to append their output to the output document, but they are free to behave differently if it's needed to do something really cool.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
