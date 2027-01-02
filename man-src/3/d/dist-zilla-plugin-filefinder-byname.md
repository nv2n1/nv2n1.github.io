---
title: "Dist::Zilla::Plugin::FileFinder::ByName(3)"
name: "dist-zilla-plugin-filefinder-byname"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-filefinder-byname/"
description: "Dist::Zilla::Plugin::FileFinder::ByName – FileFinder matching on pathnames"
---

<p>Dist::Zilla::Plugin::FileFinder::ByName – FileFinder matching on pathnames</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [FileFinder::ByName / MyFiles]
  dir   = bin     ; look in the bin/ directory
  dir   = lib     ; and the lib/ directory
  file  = *.pl    ; for .pl files
  match = \.pm$   ; and for .pm files
  skip  = ignore  ; that don't have "ignore" in the path</code></pre><h2>DESCRIPTION</h2>
<p>FileFinder::ByName is a FileFinder that selects files by matching the criteria you specify against the pathname.</p>
<p>There are three types of criteria you can use. &quot;dir&quot; limits the search to a particular directory. &quot;match&quot; is a regular expression that must match the pathname. &quot;skip&quot; is a regular expression that must not match the pathname.</p>
<p>Each key can be specified multiple times. Multiple occurrences of the same key are ORed together. Different keys are ANDed together. That means that to be selected, a file must be located in one of the &quot;dir&quot;s, must match one of the &quot;match&quot; regexs, and must not match any of the &quot;skip&quot; regexs.</p>
<p>Note that &quot;file&quot; and &quot;match&quot; are considered to be the <i>same</i> key. They're just different ways to write a regex that the pathname must match.</p>
<p>Omitting a particular key means that criterion will not apply to the search. Omitting all keys will select every file in your dist.</p>
<p>Note: If you need to OR different types of criteria, then use more than one instance of FileFinder::ByName. A FileFinderUser should allow you to specify more than one FileFinder to use.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>dir</h3>
<p>The file must be located in one of the specified directories (relative to the root directory of the dist).</p> <h3>file</h3>
<p>The filename must match one of the specified patterns (which are converted to regexs using Text::Glob and combined with any &quot;match&quot; rules).</p> <h3>match</h3>
<p>The pathname must match one of these regular expressions.</p> <h3>skip</h3>
<p>The pathname must <i>not</i> match any of these regular expressions.</p> <h2>CREDITS</h2>
<p>This plugin was originally contributed by Christopher J. Madsen.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
