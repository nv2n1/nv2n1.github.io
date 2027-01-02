---
title: "Perlude::Lazy(3)"
name: "perlude-lazy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlude-lazy/"
description: "Perlude::Lazy"
---

<h2>Perlude::Lazy</h2>
<p>An experimentation of implementing real lazy lists in Perl5. For real world usecases, please use Perlude instead.</p> <h2>SYNOPSIS</h2>
<p>Haskell prelude miss you when you write perl stuff? Perlude is a port of the most common keywords. Some other keywords where added when there is no haskell equivalent.</p><p>Example: in haskell you can write</p><pre><code>    nat        = [0..]
    is_even x  = ( x `mod` 2 ) == 0
    evens      = filter is_even
    main       =  mapM_ print
        $ take 10
        $ evens nat</code></pre><p>in perlude, the same code will be:</p><pre><code>    use Perlude;
    my $nat = enlist { state $x = 0; $x++ };
    sub is_even { ($_ % 2) == 0 }
    sub evens   { filter {is_even} shift }
    traverse {say} take 10, evens $nat</code></pre><h2>FUNCTIONS</h2>
<p>all the Perlude documentation is relevant. just replace sub by enlist</p>
