---
title: "PDL::Complex::Overloads(3)"
name: "pdl-complex-overloads"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-complex-overloads/"
description: "PDL::Complex::Overloads – subclass of Math::Complex with overload fallbacks"
---

<p>PDL::Complex::Overloads – subclass of Math::Complex with overload fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>  require PDL::Complex::Overloads;
  my $same = PDL::Complex::Overloads::cplx(1, 2) eq '1+2i';</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass whose only purpose is to provide Math::Complex's overloads but with &quot;fallback&quot; true, mainly to allow string-comparison for backwards compatibility.</p> <h2>AUTHOR</h2>
<p>Ed J</p> <h2>SEE ALSO</h2>
<p>Math::Complex</p>
