---
title: "Syntax::Feature::Junction(3)"
name: "syntax-feature-junction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-feature-junction/"
description: "Syntax::Feature::Junction – Provide keywords for any, all, none, or one"
---

<p>Syntax::Feature::Junction – Provide keywords for any, all, none, or one</p> <h2>SYNOPSIS</h2>
<pre><code>  use syntax 'junction';
  if (any(@grant) eq 'su') {
    ...
  }
  if (all($foo, $bar) &gt;= 10) {
    ...
  }
  if (qr/^\d+$/ == all(@answers)) {
    ...
  }
  if (all(@input) &lt;= @limits) {
    ...
  }
  if (none(@pass) eq 'password') {
    ...
  }
  if (one(@answer) == 42) {
    ...
  }</code></pre><p>or if you want to rename an export, use Sub::Exporter options:</p><pre><code>  use syntax 'junction' =&gt; {
    any =&gt; { -as =&gt; 'robot_any' }
  };
  if (robot_any(@grant) eq 'su') {
    ...
  }</code></pre><p>The full documentation for this module is in Syntax::Keyword::Junction. This is just a way to use the sugar that syntax gives us.</p><h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/haarg/Syntax-Keyword-Junction/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</li> <li>Carl Franks</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
