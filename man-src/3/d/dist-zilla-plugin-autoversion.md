---
title: "Dist::Zilla::Plugin::AutoVersion(3)"
name: "dist-zilla-plugin-autoversion"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-autoversion/"
description: "Dist::Zilla::Plugin::AutoVersion – take care of numbering versions so you don't have to"
---

<p>Dist::Zilla::Plugin::AutoVersion – take care of numbering versions so you don't have to</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin automatically produces a version string, generally based on the current time. By default, it will be in the format: 1.yyDDDn</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>major</h3>
<p>The &quot;major&quot; attribute is just an integer that is meant to store the major version number. If no value is specified in configuration, it will default to 1.</p>
<p>This attribute's value can be referred to in the autoversion format template.</p> <h3>format</h3>
<p>The format is a Text::Template string that will be rendered to form the version. It is meant to access to one variable, $major, and one subroutine, &quot;cldr&quot;, which will format the current time (in GMT) using CLDR patterns (for which consult the DateTime documentation).</p>
<p>The default value is:</p>

<pre>  {{ $major }}.{{ cldr('yyDDD') }}
  {{ sprintf('%01u', ($ENV{N} || 0)) }}
  {{$ENV{DEV} ? (sprintf '_%03u', $ENV{DEV}) : ''}}
</pre> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: PkgVersion, PodVersion, NextRelease.</p>
<p>Dist::Zilla roles: VersionProvider, TextTemplate.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
