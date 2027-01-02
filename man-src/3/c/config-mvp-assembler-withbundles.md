---
title: "Config::MVP::Assembler::WithBundles(3)"
name: "config-mvp-assembler-withbundles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-assembler-withbundles/"
description: "Config::MVP::Assembler::WithBundles – a role to make assemblers expand bundles"
---

<p>Config::MVP::Assembler::WithBundles – a role to make assemblers expand bundles</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>Config::MVP::Assembler::WithBundles is a role to be composed into a Config::MVP::Assembler subclass. It allows some sections of configuration to be treated as bundles. When any section is ended, if that section represented a bundle, its bundle contents will be unrolled and will replace it in the sequence.</p>
<p>A package is considered a bundle if &quot;package_bundle_method&quot; returns a defined value (which is the name of a method that will be called on that package to retrieve its bundle config).</p>

<pre>  my $method = $assembler-&gt;package_bundle_method($package);
</pre>
<p>The default implementation looks for a method called &quot;mvp_bundle_config&quot;, but &quot;package_bundle_method&quot; can be replaced with one that returns the name of a different bundle-identifying method-name.</p>
<p>Bundles are expanded by a call to the assembler's &quot;replace_bundle_with_contents&quot; method, like this:</p>

<pre>  $assembler-&gt;replace_bundle_with_contents($section, $method);
</pre> <h3>replace_bundle_with_contents</h3>
<p>The default &quot;replace_bundle_with_contents&quot; method deletes the section from the sequence. It then gets a description of the new sections to introduce, like this:</p>

<pre>  my @new_config = $bundle_section-&gt;package-&gt;$method({
    name    =&gt; $bundle_section-&gt;name,
    package =&gt; $bundle_section-&gt;package,
    payload =&gt; $bundle_section-&gt;payload,
  });
</pre>
<p>(We pass a hashref rather than a section so that bundles can be expanded synthetically without having to laboriously create a new Section.)</p>
<p>The returned @new_config is a list of arrayrefs, each of which has three entries:</p>

<pre>  [ $name, $package, $payload ]
</pre>
<p>Each arrayref is converted into a section in the sequence. The $payload should be an arrayref of name/value pairs to be added to the created section.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
