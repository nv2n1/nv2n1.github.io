---
title: "Imager::Font::Test(3)"
name: "imager-font-test"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-font-test/"
description: "Imager::Font::Test – font driver producing consistent output for tests."
---

<p>Imager::Font::Test – font driver producing consistent output for tests.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $font = Imager::Font::Test-&gt;new;
  # use $font where you use other fonts</code></pre><h2>DESCRIPTION</h2>
<p>Imager::Font::Test is intended to produce consistent output without being subject to the inconsistent output produced by different versions of font libraries.</p>
<p>The output is simple box for the whole string.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
