---
title: "Code::TidyAll::Plugin::PerlTidy(3)"
name: "code-tidyall-plugin-perltidy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-perltidy/"
description: "Code::TidyAll::Plugin::PerlTidy – Use perltidy with tidyall"
---

<p>Code::TidyAll::Plugin::PerlTidy – Use perltidy with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   # In configuration:
   ; Configure in-line
   ;
   [PerlTidy]
   select = lib/**/*.pm
   argv = --noll
   ; or refer to a .perltidyrc in the same directory
   ;
   [PerlTidy]
   select = lib/**/*.pm
   argv = --profile=$ROOT/.perltidyrc</code></pre><h2>DESCRIPTION</h2>
<p>Runs perltidy, a Perl tidier.</p> <h2>INSTALLATION</h2>
<p>Install perltidy from CPAN.</p>

<pre>    cpanm perltidy
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;perltidy&quot;.</p>
<p>If you are using &quot;Perl::Tidy&quot; version 20220101 or newer, than the &quot;--encode-output-strings&quot; flag will be appended to whatever you supply. In this case, you should ensure that you are <i>not</i> passing a &quot;--character-encoding&quot; (&quot;-enc&quot;) or &quot;-utf8&quot; flag to perltidy as well.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
