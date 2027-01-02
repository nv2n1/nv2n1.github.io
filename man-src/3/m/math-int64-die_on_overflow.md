---
title: "Math::Int64::die_on_overflow(3)"
name: "math-int64-die_on_overflow"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-int64-die_on_overflow/"
description: "Math::Int64::die_on_overflow – catch overflows when using Math::Int64"
---

<p>Math::Int64::die_on_overflow – catch overflows when using Math::Int64</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Int64 qw(uint64);
  use Math::Int64::die_on_overflow;
  my $number = uint64(2**32);
  say($number * $number); # overflow error!</code></pre><h2>SEE ALSO</h2>
<p>Math::Int64.</p>
