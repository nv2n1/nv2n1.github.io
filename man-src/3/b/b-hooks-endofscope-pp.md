---
title: "B::Hooks::EndOfScope::PP(3)"
name: "b-hooks-endofscope-pp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-hooks-endofscope-pp/"
description: "B::Hooks::EndOfScope::PP – Execute code after a scope finished compilation - PP implementation"
---

<p>B::Hooks::EndOfScope::PP – Execute code after a scope finished compilation - PP implementation</p> <h2>VERSION</h2>
<p>version 0.28</p> <h2>DESCRIPTION</h2>
<p>This is the pure-perl implementation of B::Hooks::EndOfScope based only on modules available as part of the perl core. Its leaner sibling B::Hooks::EndOfScope::XS will be automatically preferred if all dependencies are available and $ENV{B_HOOKS_ENDOFSCOPE_IMPLEMENTATION} is not set to 'PP'.</p> <h2>FUNCTIONS</h2> <h3>on_scope_end</h3>
<pre>    on_scope_end { ... };
    on_scope_end $code;
</pre>
<p>Registers $code to be executed after the surrounding scope has been compiled.</p>
<p>This is exported by default. See Sub::Exporter on how to customize it.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=B-Hooks-EndOfScope&gt; (or bug-B-Hooks-EndOfScope@rt.cpan.org &lt;mailto:bug-B-Hooks-EndOfScope@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Peter Rabbitson &lt;ribasushi@leporine.io&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
