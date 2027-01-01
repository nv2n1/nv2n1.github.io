---
title: "B::Hooks::EndOfScope(3)"
name: "b-hooks-endofscope"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-hooks-endofscope/"
description: "B::Hooks::EndOfScope – Execute code after a scope finished compilation"
---

<p>B::Hooks::EndOfScope – Execute code after a scope finished compilation</p> <h2>VERSION</h2>
<p>version 0.28</p> <h2>SYNOPSIS</h2>
<pre><code>    on_scope_end { ... };</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to execute code when perl finished compiling the surrounding scope.</p> <h2>FUNCTIONS</h2> <h3>on_scope_end</h3>
<pre>    on_scope_end { ... };
    on_scope_end $code;
</pre>
<p>Registers $code to be executed after the surrounding scope has been compiled.</p>
<p>This is exported by default. See Sub::Exporter on how to customize it.</p> <h2>LIMITATIONS</h2> <h3>Pure-perl mode caveat</h3>
<p>This caveat applies to <b>any</b> version of perl where Variable::Magic is unavailable or otherwise disabled.</p>
<p>While Variable::Magic has access to some very dark sorcery to make it possible to throw an exception from within a callback, the pure-perl implementation does not have access to these hacks. Therefore, what would have been a <b>compile-time exception</b> is instead <b>converted to a</b> <b>warning</b>, and your execution will continue as if the exception never happened.</p>
<p>To explicitly request an XS (or PP) implementation one has two choices. Either to import from the desired implementation explicitly:</p>

<pre> use B::Hooks::EndOfScope::XS
   or
 use B::Hooks::EndOfScope::PP
</pre>
<p>or by setting $ENV{B_HOOKS_ENDOFSCOPE_IMPLEMENTATION} to either &quot;XS&quot; or &quot;PP&quot;.</p> <h3>Perl 5.8.0 ~ 5.8.3</h3>
<p>Due to a core interpreter bug <br/> &lt;https://rt.perl.org/Public/Bug/Display.html?id=27040#txn-82797&gt; present in older perl versions, the implementation of B::Hooks::EndOfScope deliberately leaks a single empty hash for every scope being cleaned. This is done to avoid the memory corruption associated with the bug mentioned above.</p>
<p>In order to stabilize this workaround use of Variable::Magic is disabled on perls prior to version 5.8.4. On such systems loading/requesting B::Hooks::EndOfScope::XS explicitly will result in a compile-time exception.</p> <h3>Perl versions 5.6.x</h3>
<p>Versions of perl before 5.8.0 lack a feature allowing changing the visibility of &quot;%^H&quot; via setting bit 17 within $^H. As such the only way to achieve the effect necessary for this module to work, is to use the &quot;local&quot; operator explicitly on these platforms. This might lead to unexpected interference with other scope-driven libraries relying on the same mechanism. On the flip side there are no such known incompatibilities at the time this note was written.</p>
<p>For further details on the unavailable behavior please refer to the test file <i>t/02-localise.t</i> included with the distribution.</p> <h2>SEE ALSO</h2>
<p>Sub::Exporter</p>
<p>Variable::Magic</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=B-Hooks-EndOfScope&gt; (or bug-B-Hooks-EndOfScope@rt.cpan.org &lt;mailto:bug-B-Hooks-EndOfScope@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Peter Rabbitson &lt;ribasushi@leporine.io&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Simon Wilper &lt;sxw@chronowerks.de&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
