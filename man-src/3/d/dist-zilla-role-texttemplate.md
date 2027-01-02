---
title: "Dist::Zilla::Role::TextTemplate(3)"
name: "dist-zilla-role-texttemplate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-texttemplate/"
description: "Dist::Zilla::Role::TextTemplate – something that renders a Text::Template template string"
---

<p>Dist::Zilla::Role::TextTemplate – something that renders a Text::Template template string</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Plugins implementing TextTemplate may call their own &quot;fill_in_string&quot; method to render templates using Text::Template.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>delim</h3>
<p>This attribute (which can't easily be set!) is a two-element array reference returning the Text::Template delimiters to use. It defaults to &quot;{{&quot; and &quot;}}&quot;.</p> <h2>METHODS</h2> <h3>fill_in_string</h3>
<pre>  my $rendered = $plugin-&gt;fill_in_string($template, \%stash, \%arg);
</pre>
<p>This uses Text::Template to fill in the given template using the variables given in the %stash. The stash becomes the HASH argument to Text::Template, so scalars must be scalar references rather than plain scalars.</p>
<p>%arg is dereferenced and passed in as extra arguments to Text::Template's &quot;new&quot; routine.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
