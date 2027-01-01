---
title: "Module::Runtime::Conflicts(3)"
name: "module-runtime-conflicts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-runtime-conflicts/"
description: "Module::Runtime::Conflicts – Provide information on conflicts for Module::Runtime"
---

<p>Module::Runtime::Conflicts – Provide information on conflicts for Module::Runtime</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>    `moose-outdated`</code></pre><p>or</p><pre><code>    use Module::Runtime::Conflicts;
    Module::Runtime::Conflicts-&gt;check_conflicts;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides conflicts checking for Module::Runtime, which had a recent release that broke some versions of Moose. It is called from Moose::Conflicts and &quot;moose-outdated&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>Dist::CheckConflicts</li> <li>Moose::Conflicts</li> <li>Dist::Zilla::Plugin::Breaks</li> <li>Dist::Zilla::Plugin::Test::CheckBreaks</li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Module-Runtime-Conflicts&gt; (or bug-Module-Runtime-Conflicts@rt.cpan.org &lt;mailto:bug-Module-Runtime-Conflicts@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/cpan-workers.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#toolchain&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#toolchain&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
