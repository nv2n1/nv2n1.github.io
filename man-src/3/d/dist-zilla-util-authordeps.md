---
title: "Dist::Zilla::Util::AuthorDeps(3)"
name: "dist-zilla-util-authordeps"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-util-authordeps/"
description: "Dist::Zilla::Util::AuthorDeps – Utils for listing your distribution's author dependencies"
---

<p>Dist::Zilla::Util::AuthorDeps – Utils for listing your distribution's author dependencies</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>extract_author_deps</h3>
<pre>  my $prereqs = extract_author_deps($dist_root, $missing_only);
</pre>
<p>This returns a reference to an array in the form:</p>

<pre>  [
    { $module1 =&gt; $ver1 },
    { $module2 =&gt; $ver2 },
    ...
  ]
</pre>
<p>Each entry is one of the likely author dependencies for the distribution at the root path $dist_root. If $missing_only is true, then prereqs that appear to be available under the running perl will not be included.</p>
<p><i>This function is not really meant to be reliable.</i> It was undocumented and subject to change at any time, but some downstream libraries chose to use it anyway. I may provide a replacement, at some point, at which point this method will be deprecated and begin issuing a warning. I have documented this method only to provide this warning!</p> <h3>format_author_deps</h3>
<pre>  my $string = format_author_deps($prereqs, $include_versions);
</pre>
<p>Given a reference to an array in the format returned by &quot;extract_author_deps&quot;, this returns a string in the form:</p>

<pre>  Module::One
  Module::Two
  Module::Three
</pre>
<p>or, if $include_versions is true:</p>

<pre>  Module::One = 1.00
  Module::Two = 1.23
  Module::Three = 8.910213
</pre>
<p><i>This function is not really meant to be reliable.</i> It was undocumented and subject to change at any time, but some downstream libraries chose to use it anyway. I may provide a replacement, at some point, at which point this method will be deprecated and begin issuing a warning. I have documented this method only to provide this warning!</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
