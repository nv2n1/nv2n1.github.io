---
title: "Data::Entropy::Algorithms(3)"
name: "data-entropy-algorithms"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-entropy-algorithms/"
description: "Data::Entropy::Algorithms – basic entropy-using algorithms"
---

<p>Data::Entropy::Algorithms – basic entropy-using algorithms</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Entropy::Algorithms
                qw(rand_bits rand_int rand_prob);
        $str = rand_bits(17);
        $i = rand_int(12345);
        $i = rand_int(Math::BigInt-&gt;new("1000000000000"));
        $j = rand_prob(1, 2, 3);
        $j = rand_prob([ 1, 2, 3 ]);
        use Data::Entropy::Algorithms qw(rand_fix rand rand_flt);
        $x = rand_fix(48);
        $x = rand(7);
        $x = rand_flt(0.0, 7.0);
        use Data::Entropy::Algorithms
                qw(pick pick_r choose choose_r shuffle shuffle_r);
        $item = pick($item0, $item1, $item2);
        $item = pick_r(\@items);
        @chosen = choose(3, $item0, $item1, $item2, $item3, $item4);
        $chosen = choose_r(3, \@items);
        @shuffled = shuffle($item0, $item1, $item2, $item3, $item4);
        $shuffled = shuffle_r(\@items);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a collection of fundamental algorithms that use entropy. They all use the entropy source mechanism described in Data::Entropy.</p> <h2>FUNCTIONS</h2>
<p>All of these functions use entropy. The entropy source is not an explicit input in any case. All functions use the current entropy source maintained by the &quot;Data::Entropy&quot; module. To select an entropy source use the &quot;with_entropy_source&quot; function in that module, or alternatively do nothing to use the default source.</p> <h3>Fundamental entropy extraction</h3>
<dl> 
<dt>rand_bits(NBITS)</dt> 
<dd>Returns NBITS bits of entropy, as a string of octets. If NBITS is not a multiple of eight then the last octet in the string has its most significant bits set to zero.</dd> 
<dt>rand_int(LIMIT)</dt> 
<dd>LIMIT must be a positive integer. Returns a uniformly-distributed random integer in the range [0, LIMIT). LIMIT may be either a native integer, a &quot;Math::BigInt&quot; object, or an integer-valued &quot;Math::BigRat&quot; object; the returned number is of the same type.</dd> 
<dt>rand_prob(PROB ...)</dt> 
 
<dt>rand_prob(PROBS)</dt> 
<dd>Returns a random integer selected with non-uniform probability. The relative probabilities are supplied as a list of non-negative integers (multiple PROB arguments) or a reference to an array of integers (the PROBS argument). The relative probabilities may be native integers, &quot;Math::BigInt&quot; objects, or integer-valued &quot;Math::BigRat&quot; objects; they must all be of the same type. At least one probability value must be positive. <p>The first relative probability value (the first PROB or the first element of PROBS) is the relative probability of returning 0. The absolute probability of returning 0 is this value divided by the total of all the relative probability values. Similarly the second value controls the probability of returning 1, and so on.</p> </dd>
</dl> <h3>Numbers</h3>
<dl> 
<dt>rand_fix(NBITS)</dt> 
<dd>Returns a uniformly-distributed random NBITS-bit fixed-point fraction in the range [0, 1). That is, the result is a randomly-chosen multiple of 2^-NBITS, the multiplier being a random integer in the range [0, 2^NBITS). The value is returned in the form of a native floating point number, so NBITS can be at most one greater than the number of bits of significand in the floating point format. <p>With NBITS = 48 the range of output values is the same as that of the Unix &quot;drand48&quot; function.</p> </dd> 
<dt>rand([LIMIT])</dt> 
<dd>Generates a random fixed-point fraction by &quot;rand_fix&quot; and then multiplies it by LIMIT, returning the result. LIMIT defaults to 1, and if it is 0 then that is also treated as 1. The length of the fixed-point fraction is 48 bits, unless that can't be represented in the native floating point type, in which case the longest possible fraction will be generated instead. <p>This is a drop-in replacement for &quot;CORE::rand&quot;: it produces exactly the same range of output values, but using the current entropy source instead of a sucky PRNG with linear relationships between successive outputs. (&quot;CORE::rand&quot; does the type of calculation described, but using the PRNG &quot;drand48&quot; to generate the fixed-point fraction.) The details of behaviour may change in the future if the behaviour of &quot;CORE::rand&quot; changes, to maintain the match.</p> <p>Where the source of a module can't be readily modified, it can be made to use this &quot;rand&quot; by an incantation such as</p>  <pre>        *Foreign::Module::rand = \&amp;Data::Entropy::Algorithms::rand;
    </pre> <p>This must be done before the module is loaded, most likely in a &quot;BEGIN&quot; block. It is also possible to override &quot;CORE::rand&quot; for all modules, by performing this similarly early:</p>  <pre>        *CORE::GLOBAL::rand = \&amp;Data::Entropy::Algorithms::rand;
    </pre> <p>This function should not be used in any new code, because the kind of output supplied by &quot;rand&quot; is hardly ever the right thing to use. The &quot;int(rand($n))&quot; idiom to generate a random integer has non-uniform probabilities of generating each possible value, except when $n is a power of two. For floating point numbers, &quot;rand&quot; can't generate most representable numbers in its output range, and the output is biased towards zero. In new code use &quot;rand_int&quot; to generate integers and &quot;rand_flt&quot; to generate floating point numbers.</p> </dd> 
<dt>rand_flt(MIN, MAX)</dt> 
<dd>Selects a uniformly-distributed real number (with infinite precision) in the range [MIN, MAX] and then rounds this number to the nearest representable floating point value, which it returns. (Actually it is only <i>as if</i> the function worked this way: in fact it never generates the number with infinite precision. It selects between the representable floating point values with the probabilities implied by this process.) <p>This can return absolutely any floating point value in the range [MIN, MAX]; both MIN and MAX themselves are possible return values. All bits of the floating point type are filled randomly, so the range of values that can be returned depends on the details of the floating point format. (See Data::Float for low-level floating point utilities.)</p> <p>The function &quot;die&quot;s if MIN and MAX are not both finite. If MIN is greater than MAX then their roles are swapped: the order of the limit parameters actually doesn't matter. If the limits are identical then that value is always returned. As a special case, if the limits are positive zero and negative zero then a zero will be returned with a randomly-chosen sign.</p> </dd>
</dl> <h3>Combinatorics</h3>
<dl> 
<dt>pick(ITEM ...)</dt> 
<dd>Randomly selects and returns one of the ITEMs. Each ITEM has equal probability of being selected.</dd> 
<dt>pick_r(ITEMS)</dt> 
<dd>ITEMS must be a reference to an array. Randomly selects and returns one of the elements of the array. Each element has equal probability of being selected. <p>This is the same operation as that performed by &quot;pick&quot;, but using references to avoid expensive copying of arrays.</p> </dd> 
<dt>choose(NCHOOSE, ITEM ...)</dt> 
<dd>Randomly selects NCHOOSE of the ITEMs. Each ITEM has equal probability of being selected. The chosen items are returned in a list in the same order in which they appeared in the argument list.</dd> 
<dt>choose_r(NCHOOSE, ITEMS)</dt> 
<dd>ITEMS must be a reference to an array. Randomly selects NCHOOSE of the elements in the array. Each element has equal probability of being selected. Returns a reference to an array containing the chosen items in the same order in which they appeared in the input array. <p>This is the same operation as that performed by &quot;choose&quot;, but using references to avoid expensive copying of arrays.</p> </dd> 
<dt>shuffle(ITEM ...)</dt> 
<dd>Reorders the ITEMs randomly, and returns them in a list in random order. Each possible order has equal probability.</dd> 
<dt>shuffle_r(ITEMS)</dt> 
<dd>ITEMS must be a reference to an array. Reorders the elements of the array randomly. Each possible order has equal probability. Returns a reference to an array containing the elements in random order. <p>This is the same operation as that performed by &quot;shuffle&quot;, but using references to avoid expensive copying of arrays.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Entropy, Data::Entropy::Source</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Maintained by Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2007, 2009, 2011, 2025 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
