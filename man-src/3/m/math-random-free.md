---
title: "Math::Random::Free(3)"
name: "math-random-free"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-free/"
description: "Math::Random::Free – free drop-in replacement for Math::Random"
---

<p>Math::Random::Free – free drop-in replacement for Math::Random</p> <h2>DESCRIPTION</h2>
<p>This is free (see below) implementation of Math::Random 0.72, serving as drop-in replacement for this module.</p> <h2>MOTIVATION</h2>
<p>Math::Random is a great and widely-used module for the generation of random numbers and permutations. Despite being open-source, Math::Random does not fulfill free open-source software definitions as established by the Open Source Initiative (&lt;https://opensource.org/osd&gt;) and the Debian Project (&lt;https://www.debian.org/social_contract#guidelines&gt;, a.k.a. DFSG). This is mostly because &quot;randlib&quot; code cannot be copied nor distributed for direct commercial advantage. Math::Random::Free is created to free the code depending on Math::Random from these limitations.</p> <h2>SUPPORT</h2>
<pre>    our @EXPORT = qw(
        random_normal
        random_permutation
        random_permuted_index
        random_set_seed_from_phrase
    );
    our @EXPORT_OK = qw(
        random_exponential
        random_normal
        random_permutation
        random_permuted_index
        random_set_seed_from_phrase
        random_uniform
        random_uniform_integer
    );
</pre> <h2>CAVEATS</h2>
<p>This module has only a subset of Math::Random subroutines (contributions welcome), implemented using either Perl core subroutines or other well-known modules. Thus Math::Random::Free is neither as complete, nor as fast, nor as random as Math::Random. Also Math::Random::Free does not aim for cryptographic security.</p>
<p>While Math::Random::Free supports seed setting, it does that differently from Math::Random. It means that one should not expect the same seed producing identical random sequences in both modules.</p>
<p>As Math::Random::Free employs List::Util for producing random permutations, these are influenced by $List::Util::RAND variable.</p> <h2>TESTED WITH</h2>
<dl> 
<dt>•</dt> 
<dd>Graph::Maker 0.02</dd>
</dl> <h2>AUTHOR</h2>
<p>Andrius Merkys, &lt;mailto:merkys@cpan.org&gt;</p>
