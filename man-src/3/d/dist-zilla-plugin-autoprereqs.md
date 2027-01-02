---
title: "Dist::Zilla::Plugin::AutoPrereqs(3)"
name: "dist-zilla-plugin-autoprereqs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-autoprereqs/"
description: "Dist::Zilla::Plugin::AutoPrereqs – automatically extract prereqs from your modules"
---

<p>Dist::Zilla::Plugin::AutoPrereqs – automatically extract prereqs from your modules</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [AutoPrereqs]
  skip = ^Foo|Bar$
  skip = ^Other::Dist</code></pre><h2>DESCRIPTION</h2>
<p>This plugin will extract loosely your distribution prerequisites from your files using Perl::PrereqScanner.</p>
<p>If some prereqs are not found, you can still add them manually with the Prereqs plugin.</p>
<p>This plugin will skip the modules shipped within your dist.</p>
<p><b>Note</b>, if you have any non-Perl files in your &quot;t/&quot; directory or other directories being scanned, be sure to mark those files' encoding as &quot;bytes&quot; with the Encoding plugin so they won't be scanned:</p>

<pre>    [Encoding]
    encoding = bytes
    match    = ^t/data/
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>finder</h3>
<p>This is the name of a FileFinder whose files will be scanned to determine runtime prerequisites. It may be specified multiple times. The default value is &quot;:InstallModules&quot; and &quot;:ExecFiles&quot;.</p> <h3>test_finder</h3>
<p>Just like &quot;finder&quot;, but for test-phase prerequisites. The default value is &quot;:TestFiles&quot;.</p> <h3>configure_finder</h3>
<p>Just like &quot;finder&quot;, but for configure-phase prerequisites. There is no default value; AutoPrereqs will not determine configure-phase prerequisites unless you set configure_finder.</p> <h3>develop_finder</h3>
<p>Just like &quot;finder&quot;, but for develop-phase prerequisites. The default value is &quot;:ExtraTestFiles&quot;.</p> <h3>skips</h3>
<p>This is an arrayref of regular expressions, derived from all the 'skip' lines in the configuration. Any module names matching any of these regexes will not be registered as prerequisites.</p> <h3>relationship</h3>
<p>The relationship used for the registered prerequisites. The default value is 'requires'; other options are 'recommends' and 'suggests'.</p> <h3>extra_scanners</h3>
<p>This is an arrayref of scanner names (as expected by Perl::PrereqScanner). It will be passed as the &quot;extra_scanners&quot; parameter to Perl::PrereqScanner.</p> <h3>scanners</h3>
<p>This is an arrayref of scanner names (as expected by Perl::PrereqScanner). If present, it will be passed as the &quot;scanners&quot; parameter to Perl::PrereqScanner, which means that it will replace the default list of scanners.</p> <h2>SEE ALSO</h2>
<p>Prereqs, Perl::PrereqScanner.</p> <h2>CREDITS</h2>
<p>This plugin was originally contributed by Jerome Quelin.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
