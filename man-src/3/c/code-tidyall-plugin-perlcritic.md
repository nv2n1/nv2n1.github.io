---
title: "Code::TidyAll::Plugin::PerlCritic(3)"
name: "code-tidyall-plugin-perlcritic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-perlcritic/"
description: "Code::TidyAll::Plugin::PerlCritic – Use perlcritic with tidyall"
---

<p>Code::TidyAll::Plugin::PerlCritic – Use perlcritic with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   ; Configure in-line
   ;
   [PerlCritic]
   select = lib/**/*.pm
   argv = --severity 5 --exclude=nowarnings
   ; or refer to a .perlcriticrc in the same directory
   ;
   [PerlCritic]
   select = lib/**/*.pm
   argv = --profile $ROOT/.perlcriticrc</code></pre><h2>DESCRIPTION</h2>
<p>Runs perlcritic, a Perl validator, and dies if any problems were found.</p> <h2>INSTALLATION</h2>
<p>Install perlcritic from CPAN.</p>

<pre>    cpanm perlcritic
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;perlcritic&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
