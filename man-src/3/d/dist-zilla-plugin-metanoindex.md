---
title: "Dist::Zilla::Plugin::MetaNoIndex(3)"
name: "dist-zilla-plugin-metanoindex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-metanoindex/"
description: "Dist::Zilla::Plugin::MetaNoIndex – Stop CPAN from indexing stuff"
---

<p>Dist::Zilla::Plugin::MetaNoIndex – Stop CPAN from indexing stuff</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [MetaNoIndex]
  directory = t/author
  directory = examples
  file = lib/Foo.pm
  package = My::Module
  namespace = My::Module</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to prevent PAUSE/CPAN from indexing files you don't want indexed. This is useful if you build test classes or example classes that are used for those purposes only, and are not part of the distribution. It does this by adding a &quot;no_index&quot; block to your <i>META.json</i> (or <i>META.yml</i>) file in your distribution.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>directories</h3>
<p>Exclude folders and everything in them, for example: <i>author.t</i></p>
<p>Aliases: &quot;folder&quot;, &quot;dir&quot;, &quot;directory&quot;</p> <h3>files</h3>
<p>Exclude a specific file, for example: <i>lib/Foo.pm</i></p>
<p>Alias: &quot;file&quot;</p> <h3>packages</h3>
<p>Exclude by package name, for example: &quot;My::Package&quot;</p>
<p>Aliases: &quot;class&quot;, &quot;module&quot;, &quot;package&quot;</p> <h3>namespaces</h3>
<p>Exclude everything under a specific namespace, for example: &quot;My::Package&quot;</p>
<p>Alias: &quot;namespace&quot;</p>
<p><b>NOTE:</b> This will not exclude the package &quot;My::Package&quot;, only everything under it like &quot;My::Package::Foo&quot;.</p> <h2>METHODS</h2> <h3>metadata</h3>
<p>Returns a reference to a hash containing the distribution's no_index metadata.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla roles: MetaProvider.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
