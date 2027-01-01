---
title: "Exporter::Tiny(3)"
name: "exporter-tiny"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tiny/"
description: "Exporter::Tiny – an exporter with the features of Sub::Exporter but only core dependencies"
---

<p>Exporter::Tiny – an exporter with the features of Sub::Exporter but only core dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyUtils;
   use base "Exporter::Tiny";
   our @EXPORT = qw(frobnicate);
   sub frobnicate { ... }
   1;
   package MyScript;
   use MyUtils "frobnicate" =&gt; { -as =&gt; "frob" };
   print frob(42);
   exit;</code></pre><h2>DESCRIPTION</h2>
<p>Exporter::Tiny supports many of Sub::Exporter's external-facing features including renaming imported functions with the &quot;-as&quot;, &quot;-prefix&quot; and &quot;-suffix&quot; options; explicit destinations with the &quot;into&quot; option; and alternative installers with the &quot;installer&quot; option. But it's written in only about 40% as many lines of code and with zero non-core dependencies.</p>
<p>Its internal-facing interface is closer to Exporter.pm, with configuration done through the @EXPORT, @EXPORT_OK and %EXPORT_TAGS package variables.</p>
<p>If you are trying to <b>write</b> a module that inherits from Exporter::Tiny, then look at:</p>
<ul> <li>Exporter::Tiny::Manual::QuickStart</li> <li>Exporter::Tiny::Manual::Exporting</li>
</ul>
<p>If you are trying to <b>use</b> a module that inherits from Exporter::Tiny, then look at:</p>
<dl> 
<dt>•</dt> 
<dd>Exporter::Tiny::Manual::Importing</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-exporter-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>Simplified interface to this module: Exporter::Shiny.</p>
<p>Less tiny version, with more features: Exporter::Almighty.</p>
<p>Other interesting exporters: Sub::Exporter, Exporter.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
