---
title: "Math::Int128::die_on_overflow(3)"
name: "math-int128-die_on_overflow"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-int128-die_on_overflow/"
description: "Math::Int128::die_on_overflow – catch overflows when using Math::Int128"
---

<p>Math::Int128::die_on_overflow – catch overflows when using Math::Int128</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Int128 qw(uint128);
  use Math::Int128::die_on_overflow;
  my $number = uint128(2**64);
  say($number * $number); # overflow error!</code></pre><h2>SEE ALSO</h2>
<p>Math::Int128.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2011, 2013 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
