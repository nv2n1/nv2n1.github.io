---
title: "Module::Compile::Opt(3)"
name: "module-compile-opt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-compile-opt/"
description: "Module::Compile::Opt – Provide options to Module::Compile"
---

<p>Module::Compile::Opt – Provide options to Module::Compile</p> <h2>SYNOPSIS</h2>
<pre><code>    &gt; export PERL5OPT=-MModule::Compile::Opt=-ext,p,pm
    &gt; perl -c lib/Foo.p
    &gt; cat lib/Foo.pm</code></pre><h2>DESCRIPTION</h2>
<p>module::Compile::Opt allows you to give runtime options to Module::Compile By default Module::Compile compiles a module in a &quot;.pm&quot; file into a &quot;.pmc&quot; file.</p> <h2>AUTHORS</h2>
<ul> <li>Ingy döt Net &lt;ingy@cpan.org&gt;</li> <li>Audrey Tang &lt;audreyt@audreyt.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2019. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
