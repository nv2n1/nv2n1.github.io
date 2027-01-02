---
title: "Dist::Zilla::App::Command::release(3)"
name: "dist-zilla-app-command-release"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-release/"
description: "Dist::Zilla::App::Command::release – release your dist to the CPAN"
---

<p>Dist::Zilla::App::Command::release – release your dist to the CPAN</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  dzil release
  dzil release --trial
  # long form, jobs takes an integer
  dzil release --jobs 9
  # short form, same as above
  dzil release -j 9</code></pre><p>This command is a very, very thin wrapper around the "release" method on the Dist::Zilla object. It will build, archive, and release your distribution using your Releaser plugins.</p><p>Available options are:</p><dl> 
<dt>&quot;--trial&quot;, will cause it to build a trial build.</dt> 
 
<dt>&quot;--jobs|-j=i&quot;, number of test jobs run in parallel using Test::Harness.</dt> 

</dl><p>The default for Test::Harness is 9. The number of parallel jobs can also be specified setting "HARNESS_OPTIONS".</p><pre><code>    HARNESS_OPTIONS=j9</code></pre><p>See Test::Harness for more details.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
