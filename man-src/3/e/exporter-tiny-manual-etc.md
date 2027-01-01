---
title: "Exporter::Tiny::Manual::Etc(3)"
name: "exporter-tiny-manual-etc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tiny-manual-etc/"
description: "Exporter::Tiny::Manual::Etc – odds and ends"
---

<p>Exporter::Tiny::Manual::Etc – odds and ends</p> <h2>DESCRIPTION</h2> <h3>Utility Functions</h3>
<p>Exporter::Tiny is itself an exporter!</p>
<p>These functions are really for internal use, but can be exported if you need them:</p>
<dl> 
<dt>mkopt(\@array)</dt> 
<dd>Similar to &quot;mkopt&quot; from Data::OptList. It doesn't support all the fancy options that Data::OptList does (&quot;moniker&quot;, &quot;require_unique&quot;, &quot;must_be&quot; and &quot;name_test&quot;) but runs about 50% faster.</dd> 
<dt>mkopt_hash(\@array)</dt> 
<dd>Similar to &quot;mkopt_hash&quot; from Data::OptList. See also &quot;mkopt&quot;.</dd>
</dl> <h3>History</h3>
<p>Type::Library had a bunch of custom exporting code which poked coderefs into its caller's stash. It needed this to be something more powerful than most exporters so that it could switch between exporting Moose, Mouse and Moo-compatible objects on request. Sub::Exporter would have been capable, but had too many dependencies for the Type::Tiny project.</p>
<p>Meanwhile Type::Utils, Types::TypeTiny and Test::TypeTiny each used the venerable Exporter.pm. However, this meant they were unable to use the features like Sub::Exporter-style function renaming which I'd built into Type::Library:</p>

<pre>   ## import &quot;Str&quot; but rename it to &quot;String&quot;.
   use Types::Standard &quot;Str&quot; =&gt; { -as =&gt; &quot;String&quot; };
</pre>
<p>And so I decided to factor out code that could be shared by all Type-Tiny's exporters into a single place: Exporter::TypeTiny.</p>
<p>As of version 0.026, Exporter::TypeTiny was also made available as Exporter::Tiny, distributed independently on CPAN. CHOCOLATEBOY had convinced me that it was mature enough to live a life of its own.</p>
<p>As of version 0.030, Type-Tiny depends on Exporter::Tiny and Exporter::TypeTiny is being phased out.</p> <h3>Obligatory Exporter Comparison</h3>
<p>Exporting is unlikely to be your application's performance bottleneck, but nonetheless here are some comparisons.</p>
<p><b>Comparative sizes according to Devel::SizeMe:</b></p>

<pre>   Exporter                     217.1Kb
   Sub::Exporter::Progressive   263.2Kb
   Exporter::Tiny               267.7Kb
   Exporter + Exporter::Heavy   281.5Kb
   Exporter::Renaming           406.2Kb
   Sub::Exporter                701.0Kb
</pre>
<p><b>Performance exporting a single sub:</b></p>

<pre>              Rate     SubExp    ExpTiny SubExpProg      ExpPM
SubExp      2489/s         --       -56%       -85%       -88%
ExpTiny     5635/s       126%         --       -67%       -72%
SubExpProg 16905/s       579%       200%         --       -16%
ExpPM      20097/s       707%       257%        19%         --
</pre>
<p>(Exporter::Renaming globally changes the behaviour of Exporter.pm, so could not be included in the same benchmarks.)</p>
<p><b>(Non-Core) Dependencies:</b></p>

<pre>   Exporter                    -1
   Exporter::Renaming           0
   Exporter::Tiny               0
   Sub::Exporter::Progressive   0
   Sub::Exporter                3
</pre>
<p><b>Features:</b></p>

<pre>                                      ExpPM   ExpTiny SubExp  SubExpProg
 Can export code symbols............. Yes     Yes     Yes     Yes      
 Can export non-code symbols......... Yes     Yes                      
 Groups/tags......................... Yes     Yes     Yes     Yes      
 Export by regexp.................... Yes     Yes                      
 Bang prefix......................... Yes     Yes                      
 Allows renaming of subs.............         Yes     Yes     Maybe    
 Install code into scalar refs.......         Yes     Yes     Maybe    
 Can be passed an &quot;into&quot; parameter...         Yes     Yes     Maybe    
 Can be passed an &quot;installer&quot; sub....         Yes     Yes     Maybe    
 Config avoids package variables.....                 Yes              
 Supports generators.................         Yes     Yes              
 Sane API for generators.............         Yes     Yes              
 Unimport............................         Yes
</pre>
<p>(Certain Sub::Exporter::Progressive features are only available if Sub::Exporter is installed.)</p> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>Exporter::Shiny, Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
