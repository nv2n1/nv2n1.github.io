---
title: "Code::TidyAll::Plugin::PerlTidySweet(3)"
name: "code-tidyall-plugin-perltidysweet"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-perltidysweet/"
description: "Code::TidyAll::Plugin::PerlTidySweet – Use perltidy-sweet with tidyall"
---

<p>Code::TidyAll::Plugin::PerlTidySweet – Use perltidy-sweet with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   # In configuration:
   ; Configure in-line
   ;
   [PerlTidySweet]
   select = lib/**/*.pm
   argv = --noll
   ; or refer to a .perltidyrc in the same directory
   ;
   [PerlTidySweet]
   select = lib/**/*.pm
   argv = --profile=$ROOT/.perltidyrc</code></pre><h2>DESCRIPTION</h2>
<p>Runs perltidy-sweet, a Perl tidier based on Perl::Tidy that also supports new syntactic sugar as provided by Method::Signature::Simple, MooseX::Method::Signatures and the p5-mop.</p> <h2>INSTALLATION</h2>
<p>Install perltidy-sweet from CPAN.</p>

<pre>    cpanm Perl::Tidy::Sweet
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;perltidy-sweet&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
