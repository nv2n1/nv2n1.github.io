---
title: "Term::Encoding(3)"
name: "term-encoding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-encoding/"
description: "Term::Encoding – Detect encoding of the current terminal"
---

<p>Term::Encoding – Detect encoding of the current terminal</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::Encoding qw(term_encoding);
  my $encoding = term_encoding;
  # ditto without exporting function
  use Term::Encoding;
  my $encoding = Term::Encoding::get_encoding();</code></pre><h2>DESCRIPTION</h2>
<p>Term::Encoding is a simple module to detect an encoding the current terminal expects, in various ways.</p> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Audrey Tang &lt;audreyt@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019 Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Locale::Maketext::Lexicon</p>
