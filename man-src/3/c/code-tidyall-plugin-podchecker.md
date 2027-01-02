---
title: "Code::TidyAll::Plugin::PodChecker(3)"
name: "code-tidyall-plugin-podchecker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-podchecker/"
description: "Code::TidyAll::Plugin::PodChecker – Use podchecker with tidyall"
---

<p>Code::TidyAll::Plugin::PodChecker – Use podchecker with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   ; Check for errors, but ignore warnings
   ;
   [PodChecker]
   select = lib/**/*.{pm,pod}
   ; Die on level 1 warnings (can also be set to 2)
   ;
   [PodChecker]
   select = lib/**/*.{pm,pod}
   warnings = 1</code></pre><h2>DESCRIPTION</h2>
<p>Runs podchecker, a POD validator, and dies if any problems were found.</p> <h2>INSTALLATION</h2>
<p>Install podchecker from CPAN.</p>

<pre>    cpanm podchecker
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>warnings</h3>
<p>The level of warnings to consider as errors - 1 or 2. By default, warnings will be ignored.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
