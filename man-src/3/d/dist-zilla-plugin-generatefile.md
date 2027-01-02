---
title: "Dist::Zilla::Plugin::GenerateFile(3)"
name: "dist-zilla-plugin-generatefile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-generatefile/"
description: "Dist::Zilla::Plugin::GenerateFile – build a custom file from only the plugin configuration"
---

<p>Dist::Zilla::Plugin::GenerateFile – build a custom file from only the plugin configuration</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [GenerateFile]
  filename    = todo/{{ $dist-&gt;name }}-master-plan.txt
  name_is_template = 1
  content_is_template = 1
  content = # Outlines the plan for world domination by {{$dist-&gt;name}}
  content =
  content = Item 1: Think of an idea!
  content = Item 2: ?
  content = Item 3: Profit!</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds a file to the distribution.</p>
<p>You can specify the content, as a sequence of lines, in your configuration. The specified filename and content might be literals or might be Text::Template templates.</p> <h3>Templating of the content</h3>
<p>If you provide &quot;content_is_template&quot; (or &quot;is_template&quot;) parameter of &quot;1&quot;, the content will be run through Text::Template. The variables $plugin and $dist will be provided, set to the [GenerateFile] plugin and the Dist::Zilla object respectively.</p>
<p>If you provide a &quot;name_is_template&quot; parameter of &quot;1&quot;, the filename will be run through Text::Template. The variables $plugin and $dist will be provided, set to the [GenerateFile] plugin and the Dist::Zilla object respectively.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>This attribute names the file you want to generate. It is required.</p> <h3>content</h3>
<p>The &quot;content&quot; attribute is an arrayref of lines that will be joined together with newlines to form the file content.</p> <h3>content_is_template, is_template</h3>
<p>This attribute is a bool indicating whether or not the content should be treated as a Text::Template template. By default, it is false.</p> <h3>name_is_template</h3>
<p>This attribute is a bool indicating whether or not the filename should be treated as a Text::Template template. By default, it is false.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
