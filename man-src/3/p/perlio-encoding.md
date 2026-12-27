---
title: "PerlIO::encoding(3)"
name: "perlio-encoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-encoding/"
description: "PerlIO::encoding – encoding layer"
---

<p>PerlIO::encoding – encoding layer</p> <h2>SYNOPSIS</h2>
<pre><code>  use PerlIO::encoding;
  open($f, "&lt;:encoding(foo)", "infoo");
  open($f, "&gt;:encoding(bar)", "outbar");
  use Encode qw(:fallbacks);
  $PerlIO::encoding::fallback = FB_PERLQQ;</code></pre><h2>DESCRIPTION</h2>
<p>This PerlIO layer opens a filehandle with a transparent encoding filter.</p>
<p>On input, it converts the bytes expected to be in the specified character set and encoding to Perl string data (Unicode and Perl's internal Unicode encoding, UTF-8). On output, it converts Perl string data into the specified character set and encoding.</p>
<p>When the layer is pushed, the current value of $PerlIO::encoding::fallback is saved and used as the CHECK argument when calling the Encode methods <b>encode()</b> and <b>decode()</b>.</p> <h2>SEE ALSO</h2>
<p>open, Encode, &quot;binmode&quot; in perlfunc, perluniintro</p>
