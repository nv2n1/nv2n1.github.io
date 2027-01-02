---
title: "Plucene::Bitvector(3)"
name: "plucene-bitvector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-bitvector/"
description: "Plucene::Bitvector – a vector of bits"
---

<p>Plucene::Bitvector – a vector of bits</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Bit::Vector::Minimal;
        my $bitvector = Plucene::Bitvector-&gt;read($stream);
        $bitvector-&gt;write($stream);
        
        my $count = $bitvector-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>A serialisable implementation of a vector of bits.</p>
<p>This subclass of Bit::Vector::Minimal allows the writing (and reading) of vectors to (and from) a Plucene stream.</p> <h2>METHODS</h2> <h3>count</h3>
<pre>        my $count = $bitvector-&gt;count;
</pre>
<p>Compute the number of one-bits.</p> <h3>write</h3>
<pre>        $bitvector-&gt;write($stream);
</pre>
<p>Write this vector to the passed in stream.</p> <h3>read</h3>
<pre>        my $bitvector = Plucene::Bitvector-&gt;read($stream);
</pre>
<p>Read from the passed in stream.</p>
