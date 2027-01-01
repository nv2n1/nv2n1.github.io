---
title: "Exporter::Shiny(3)"
name: "exporter-shiny"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-shiny/"
description: "Exporter::Shiny – shortcut for Exporter::Tiny"
---

<p>Exporter::Shiny – shortcut for Exporter::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>   use Exporter::Shiny qw( foo bar );</code></pre><p>Is a shortcut for:</p><pre><code>   use base "Exporter::Tiny";
   push our(@EXPORT_OK), qw( foo bar );</code></pre><p>For compatibility with Sub::Exporter, the following longer syntax is also supported:</p><pre><code>   use Exporter::Shiny -setup =&gt; {
      exports =&gt; [qw( foo bar )],
   };</code></pre><h2>DESCRIPTION</h2>
<p>This is a very small wrapper to simplify using Exporter::Tiny.</p>
<p>It does the following:</p>
<ul> <li>Marks your package as loaded in %INC;</li> <li>Pushes any function names in the import list onto your @EXPORT_OK; and</li> <li>Pushes &quot;Exporter::Tiny&quot; onto your @ISA.</li>
</ul>
<p>It doesn't set up %EXPORT_TAGS or @EXPORT, but there's nothing stopping you doing that yourself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-exporter-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>This module is just a wrapper around Exporter::Tiny, so take a look at Exporter::Tiny::Manual::QuickStart and Exporter::Tiny::Manual::Exporting for further information on what features are available.</p>
<p>Other interesting exporters: Sub::Exporter, Exporter.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
