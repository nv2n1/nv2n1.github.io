---
title: "Dist::Zilla::Plugin::PkgVersion(3)"
name: "dist-zilla-plugin-pkgversion"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-pkgversion/"
description: "Dist::Zilla::Plugin::PkgVersion – add a $VERSION to your packages"
---

<p>Dist::Zilla::Plugin::PkgVersion – add a $VERSION to your packages</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>in dist.ini</p><pre><code>  [PkgVersion]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin will add lines like the following to each package in each Perl module or program (more or less) within the distribution:</p>

<pre>  $MyModule::VERSION = '0.001';
</pre>
<p>or</p>

<pre>  { our $VERSION = '0.001'; }
</pre>
<p>...where 0.001 is the version of the dist, and MyModule is the name of the package being given a version. (In other words, it always uses fully-qualified names to assign versions.)</p>
<p>It will skip any package declaration that includes a newline between the &quot;package&quot; keyword and the package name, like:</p>

<pre>  package
    Foo::Bar;
</pre>
<p>This sort of declaration is also ignored by the CPAN toolchain, and is typically used when doing monkey patching or other tricky things.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>die_on_existing_version</h3>
<p>If true, then when PkgVersion sees an existing $VERSION assignment, it will throw an exception rather than skip the file. This attribute defaults to false.</p> <h3>die_on_line_insertion</h3>
<p>By default, PkgVersion looks for a blank line after each &quot;package&quot; statement. If it finds one, it inserts the $VERSION assignment on that line. If it doesn't, it will insert a new line, which means the shipped copy of the module will have different line numbers (off by one) than the source. If &quot;die_on_line_insertion&quot; is true, PkgVersion will raise an exception rather than insert a new line.</p> <h3>use_package</h3>
<p>This option, if true, will not insert an assignment to $VERSION but will replace the existing &quot;package&quot; declaration with one that includes a version like:</p>

<pre>  package Module::Name 0.001;
</pre> <h3>use_our</h3>
<p>The idea here was to insert &quot;{ our $VERSION = '0.001'; }&quot; instead of &quot;$Module::Name::VERSION = '0.001';&quot;. It turns out that this causes problems with some analyzers. Use of this feature is deprecated.</p>
<p>Something else will replace it in the future.</p> <h3>use_begin</h3>
<p>If true, the version assignment is wrapped in a BEGIN block. This may help in rare cases, such as when DynaLoader has to be called at BEGIN time, and requires VERSION. This option should be needed rarely.</p>
<p>Also note that assigning to $VERSION before the module has finished compiling can lead to confused behavior with attempts to determine whether a module was successfully loaded on perl v5.8.</p> <h3>finder</h3>
<p>This is the name of a FileFinder for finding modules to edit. The default value is &quot;:InstallModules&quot; and &quot;:ExecFiles&quot;; this option can be used more than once.</p>
<p>Other predefined finders are listed in &quot;default_finders&quot; in Dist::Zilla::Role::FileFinderUser. You can define your own with the [FileFinder::ByName] and [FileFinder::Filter] plugins.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: PodVersion, AutoVersion, NextRelease.</p>
<p>Other Dist::Zilla plugins: OurPkgVersion inserts version numbers using &quot;our $VERSION = '...';&quot; and without changing line numbers</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
