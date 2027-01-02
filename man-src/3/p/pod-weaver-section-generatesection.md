---
title: "Pod::Weaver::Section::GenerateSection(3)"
name: "pod-weaver-section-generatesection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-generatesection/"
description: "Pod::Weaver::Section::GenerateSection – add pod section from an interpolated piece of text"
---

<p>Pod::Weaver::Section::GenerateSection – add pod section from an interpolated piece of text</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>SYNOPSIS</h2>
<p>In your weaver.ini</p><pre><code>  [GenerateSection]
  title = HOMEPAGE
  text  = This is the POD for distribution {{$name}}. Check out what we have
  text  = been up to at {{$homepage}}</code></pre><p>The title value can be omited if passed as the plugin name:</p><pre><code>  [GenerateSection / HOMEPAGE]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows the creation of simple text sections, with or without the use of Text::Template for templated text.</p>
<p>The &quot;text&quot; parameters become the lines of the template.</p>
<p>The values of text are concatenated and variable names with matching values on the distribution are interpolated. Specifying the heading level allows one to write down a rather long section of POD text without need for extra files. For example:</p>

<pre>  [GenerateSection / FEEDBACK]
  head = 1
  [GenerateSection / Reporting bugs]
  head = 2
  text = Please report bugs when you find them. While we do have a mailing
  text = list, please use the bug tracker at {{$bugtracker_web}}
  text = to report bugs
  [GenerateSection / Homegape]
  head = 2
  text = Also, come check out our other projects at
  text = {{$homepage}}
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>text</h3>
<p>The text to be added to the section. Multiple values are allowed and will be concatenated. Certain sequences on the text will be replaced (see below).</p> <h3>head</h3>
<p>This is the <i>X</i> to use in the &quot;=headX&quot; that's created. If it's 0 then no heading is added. It defaults to 1.</p> <h3>title</h3>
<p>The title for this section. If none is given, the plugin's name is used.</p> <h3>main_module_only</h3>
<p>If true, this attribute indicates that only the main module's Pod should be altered. By default, it is false.</p> <h3></h3>
<p>If true, the text is treated as a Text::Template template and rendered. This attribute <b>is true by default</b>.</p> <h3>delim</h3>
<p>If given, this must be an arrayref with two elements. These will be the opening and closing delimiters of template variable sections. By default they are &quot;{{&quot; and &quot;}}&quot;.</p> <h2>TEMPLATE RENDERING</h2>
<p>When rendering as a template, the variables $plugin, $dist, and $distmeta will be provided, set to the GenerateSection plugin, &quot;Dist::Zilla&quot; object, and the distribution metadata hash respectively. For convenience, the following variables are also set:</p>
<ul> <li>$name</li> <li>$version</li> <li>$homepage</li> <li>$repository_web</li> <li>$repository_url</li> <li>$bugtracker_web</li> <li>$bugtracker_email</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
