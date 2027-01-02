---
title: "Pod::Weaver::PluginBundle::Default(3)"
name: "pod-weaver-pluginbundle-default"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-pluginbundle-default/"
description: "Pod::Weaver::PluginBundle::Default – a bundle for the most commonly-needed prep work for a pod document"
---

<p>Pod::Weaver::PluginBundle::Default – a bundle for the most commonly-needed prep work for a pod document</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This is the bundle used by default (specifically by Pod::Weaver's &quot;new_with_default_config&quot; method). It may change over time, but should remain fairly conservative and straightforward.</p>
<p>It is nearly equivalent to the following:</p>

<pre>  [@CorePrep]
  [-SingleEncoding]
  [Name]
  [Version]
  [Region  / prelude]
  [Generic / SYNOPSIS]
  [Generic / DESCRIPTION]
  [Generic / OVERVIEW]
  [Collect / ATTRIBUTES]
  command = attr
  [Collect / METHODS]
  command = method
  [Collect / FUNCTIONS]
  command = func
  [Leftovers]
  [Region  / postlude]
  [Authors]
  [Legal]
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
