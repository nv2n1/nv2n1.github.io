---
title: "Dist::Zilla::Plugin::RemovePrereqs(3)"
name: "dist-zilla-plugin-removeprereqs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-removeprereqs/"
description: "Dist::Zilla::Plugin::RemovePrereqs – a plugin to remove gathered prereqs"
---

<p>Dist::Zilla::Plugin::RemovePrereqs – a plugin to remove gathered prereqs</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [RemovePrereqs]
  remove = Foo::Bar
  remove = MRO::Compat</code></pre><p>This will remove any prerequisite of any type from any prereq phase. This is useful for eliminating incorrectly detected prereqs.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Dist::Zilla plugins: Prereqs, AutoPrereqs.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
