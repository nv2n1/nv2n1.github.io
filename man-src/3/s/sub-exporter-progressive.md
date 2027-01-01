---
title: "Sub::Exporter::Progressive(3)"
name: "sub-exporter-progressive"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-progressive/"
description: "Sub::Exporter::Progressive – Only use Sub::Exporter if you need it"
---

<p>Sub::Exporter::Progressive – Only use Sub::Exporter if you need it</p> <h2>VERSION</h2>
<p>version 0.001013</p> <h2>SYNOPSIS</h2>
<pre><code> package Syntax::Keyword::Gather;
 use Sub::Exporter::Progressive -setup =&gt; {
   exports =&gt; [qw( break gather gathered take )],
   groups =&gt; {
     default =&gt; [qw( break gather gathered take )],
   },
 };
 # elsewhere
 # uses Exporter for speed
 use Syntax::Keyword::Gather;
 # somewhere else
 # uses Sub::Exporter for features
 use Syntax::Keyword::Gather 'gather', take =&gt; { -as =&gt; 'grab' };</code></pre><h2>DESCRIPTION</h2>
<p>Sub::Exporter is an incredibly powerful module, but with that power comes great responsibility, er- as well as some runtime penalties. This module is a &quot;Sub::Exporter&quot; wrapper that will let your users just use Exporter if all they are doing is picking exports, but use &quot;Sub::Exporter&quot; if your users try to use &quot;Sub::Exporter&quot;'s more advanced features, like renaming exports, if they try to use them.</p>
<p>Note that this module will export @EXPORT, @EXPORT_OK and %EXPORT_TAGS package variables for &quot;Exporter&quot; to work. Additionally, if your package uses advanced &quot;Sub::Exporter&quot; features like currying, this module will only ever use &quot;Sub::Exporter&quot;, so you might as well use it directly.</p> <h2>CONTRIBUTORS</h2>
<p>ilmari - Dagfinn Ilmari Mannsåker (cpan:ILMARI) &lt;ilmari@ilmari.org&gt;</p>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p>
<p>leont - Leon Timmermans (cpan:LEONT) &lt;leont@cpan.org&gt;</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;Sub-Exporter-Progressive@afoolishmanifesto.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
