---
title: "Module::Versions::Report(3)"
name: "module-versions-report"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-versions-report/"
description: "Module::Versions::Report – report versions of all modules in memory"
---

<p>Module::Versions::Report -- report versions of all modules in memory</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::Versions::Report;
  
  ...and any code you want...</code></pre><p>This will run all your code normally, but then as the Perl interpreter is about to exit, it will print something like:</p><pre><code>  Perl v5.6.1 under MSWin32.
   Modules in memory:
    attributes;
    AutoLoader v5.58;
    Carp;
    Config;
    DynaLoader v1.04;
    Exporter v5.562;
    Module::Versions::Report v1.01;
    HTML::Entities v1.22;
    HTML::HeadParser v2.15;
    HTML::Parser v3.25;
    [... and whatever other modules were loaded that session...]</code></pre><p>Consider its use from the command line:</p><pre><code>  % perl -MModule::Versions::Report -MLWP -e 1
  Perl v5.6.1 under MSWin32.
   Modules in memory:
    attributes;
    AutoLoader v5.58;
    [...]</code></pre><h2>DESCRIPTION</h2>
<p>I often get email from someone reporting a bug in a module I've written. I email back, asking what version of the module it is, what version of Perl on what OS, and sometimes what version of some relevent third library (like XML::Parser). They reply, saying &quot;Perl 5&quot;. I say &quot;I need the exact version, as reported by &quot;perl -v&quot;&quot;. They tell me. And I say &quot;I, uh, also asked about the version of my module and XML::Parser [or whatever]&quot;. They say &quot;Oh yeah. It's 2.27&quot;. &quot;Is that my module or XML::Parser?&quot; &quot;XML::Parser.&quot; &quot;OK, and what about my module's version?&quot; &quot;Ohyeah. That's 3.11.&quot; By this time, days have passed, and what should have been a simple operation -- reporting the version of Perl and relevent modules, has been needlessly complicated.</p>
<p>This module is for simplifying that task. If you add &quot;use Module::Versions::Report;&quot; to a program (especially handy if your program is one that demonstrates a bug in some module), then when the program has finished running, you well get a report detailing the all modules in memory, and noting the version of each (for modules that defined a $VERSION, at least).</p> <h2>USING</h2> <h3>Importing</h3>
<p>If this package is imported then END block is set, and report printed to stdout on a program exit, so use &quot;use Module::Versions::Report;&quot; if you need a report on exit or &quot;use Module::Versions::Report ();&quot; otherwise and call report or print_report functions yourself.</p> <h3>report and print_report functions</h3>
<p>The first one returns preformatted report as a string, the latter outputs a report to stdout.</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2001-2003 Sean M. Burke. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>MAINTAINER</h2>
<p>Ruslan U. Zakirov &lt;ruz@bestpractical.com&gt;</p> <h2>AUTHOR</h2>
<p>Sean M. Burke, &lt;sburke@cpan.org&gt;</p>
