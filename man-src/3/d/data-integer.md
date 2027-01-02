---
title: "Data::Integer(3)"
name: "data-integer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-integer/"
description: "Data::Integer – details of the native integer data type"
---

<p>Data::Integer – details of the native integer data type</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Integer qw(natint_bits);
    $n = natint_bits;
    # and other constants; see text
    use Data::Integer qw(nint sint uint nint_is_sint nint_is_uint);
    $ni = nint($ni);
    $si = sint($si);
    $ui = uint($ui);
    if(nint_is_sint($ni)) { ...
    if(nint_is_uint($ni)) { ...
    use Data::Integer qw(
        nint_sgn sint_sgn uint_sgn
        nint_abs sint_abs uint_abs
        nint_cmp sint_cmp uint_cmp
        nint_min sint_min uint_min
        nint_max sint_max uint_max
        nint_neg sint_neg uint_neg
        nint_add sint_add uint_add
        nint_sub sint_sub uint_sub);
    $sn = nint_sgn($ni);
    $sn = sint_sgn($si);
    $sn = uint_sgn($ui);
    $ni = nint_abs($ni);
    $si = sint_abs($si);
    $ui = uint_abs($ui);
    @sorted_nints = sort { nint_cmp($a, $b) } @nints;
    @sorted_sints = sort { sint_cmp($a, $b) } @sints;
    @sorted_uints = sort { uint_cmp($a, $b) } @uints;
    $ni = nint_min($na, $nb);
    $si = sint_min($sa, $sb);
    $ui = uint_min($ua, $ub);
    $ni = nint_max($na, $nb);
    $si = sint_max($sa, $sb);
    $ui = uint_max($ua, $ub);
    $ni = nint_neg($ni);
    $si = sint_neg($si);
    $ui = uint_neg($ui);
    $ni = nint_add($na, $nb);
    $si = sint_add($sa, $sb);
    $ui = uint_add($ua, $ub);
    $ni = nint_sub($na, $nb);
    $si = sint_sub($sa, $sb);
    $ui = uint_sub($ua, $ub);
    use Data::Integer qw(
        sint_shl uint_shl
        sint_shr uint_shr
        sint_rol uint_rol
        sint_ror uint_ror);
    $si = sint_shl($si, $dist);
    $ui = uint_shl($ui, $dist);
    $si = sint_shr($si, $dist);
    $ui = uint_shr($ui, $dist);
    $si = sint_rol($si, $dist);
    $ui = uint_rol($ui, $dist);
    $si = sint_ror($si, $dist);
    $ui = uint_ror($ui, $dist);
    use Data::Integer qw(
        nint_bits_as_sint nint_bits_as_uint
        sint_bits_as_uint uint_bits_as_sint);
    $si = nint_bits_as_sint($ni);
    $ui = nint_bits_as_uint($ni);
    $ui = sint_bits_as_uint($si);
    $si = uint_bits_as_sint($ui);
    use Data::Integer qw(
        sint_not uint_not
        sint_and uint_and
        sint_nand uint_nand
        sint_andn uint_andn
        sint_or uint_or
        sint_nor uint_nor
        sint_orn uint_orn
        sint_xor uint_xor
        sint_nxor uint_nxor
        sint_mux uint_mux);
    $si = sint_not($si);
    $ui = uint_not($ui);
    $si = sint_and($sa, $sb);
    $ui = uint_and($ua, $ub);
    $si = sint_nand($sa, $sb);
    $ui = uint_nand($ua, $ub);
    $si = sint_andn($sa, $sb);
    $ui = uint_andn($ua, $ub);
    $si = sint_or($sa, $sb);
    $ui = uint_or($ua, $ub);
    $si = sint_nor($sa, $sb);
    $ui = uint_nor($ua, $ub);
    $si = sint_orn($sa, $sb);
    $ui = uint_orn($ua, $ub);
    $si = sint_xor($sa, $sb);
    $ui = uint_xor($ua, $ub);
    $si = sint_nxor($sa, $sb);
    $ui = uint_nxor($ua, $ub);
    $si = sint_mux($sa, $sb, $sc);
    $ui = uint_mux($ua, $ub, $uc);
    use Data::Integer qw(
        sint_madd uint_madd
        sint_msub uint_msub
        sint_cadd uint_cadd
        sint_csub uint_csub
        sint_sadd uint_sadd
        sint_ssub uint_ssub);
    $si = sint_madd($sa, $sb);
    $ui = uint_madd($ua, $ub);
    $si = sint_msub($sa, $sb);
    $ui = uint_msub($ua, $ub);
    ($carry, $si) = sint_cadd($sa, $sb, $carry);
    ($carry, $ui) = uint_cadd($ua, $ub, $carry);
    ($carry, $si) = sint_csub($sa, $sb, $carry);
    ($carry, $ui) = uint_csub($ua, $ub, $carry);
    $si = sint_sadd($sa, $sb);
    $ui = uint_sadd($ua, $ub);
    $si = sint_ssub($sa, $sb);
    $ui = uint_ssub($ua, $ub);
    use Data::Integer qw(natint_hex hex_natint);
    print natint_hex($value);
    $value = hex_natint($string);</code></pre><h2>DESCRIPTION</h2>
<p>This module is about the native integer numerical data type. A native integer is one of the types of datum that can appear in the numeric part of a Perl scalar. This module supplies constants describing the native integer type.</p>
<p>There are actually two native integer representations: signed and unsigned. Both are handled by this module.</p> <h2>NATIVE INTEGERS</h2>
<p>Each native integer format represents a value using binary place value, with some fixed number of bits. The number of bits is the same for both signed and unsigned representations. In each case the least-significant bit has the value 1, the next 2, the next 4, and so on. In the unsigned representation, this pattern continues up to and including the most-significant bit, which for a 32-bit machine therefore has the value 2^31 (2147483648). The unsigned format cannot represent any negative numbers.</p>
<p>In the signed format, the most-significant bit is exceptional, having the negation of the value that it does in the unsigned format. Thus on a 32-bit machine this has the value -2^31 (-2147483648). Values with this bit set are negative, and those with it clear are non-negative; this bit is also known as the &quot;sign bit&quot;.</p>
<p>It is usual in machine arithmetic to use one of these formats at a time, for example to add two signed numbers yielding a signed result. However, Perl has a trick: a scalar with a native integer value contains an additional flag bit which indicates whether the signed or unsigned format is being used. It is therefore possible to mix signed and unsigned numbers in arithmetic, at some extra expense.</p> <h2>CONSTANTS</h2>
<p>Each of the extreme-value constants has two names, a short one and a long one. The short names are more convenient to use, but the long names are clearer in a context where other similar constants exist.</p>
<p>Due to the risks of Perl changing the behaviour of a native integer value that has been involved in floating point arithmetic (see &quot;BUGS&quot;), the extreme-value constants are actually non-constant functions that always return a fresh copy of the appropriate value. The returned value is always a pure native integer value, unsullied by floating point or string operations.</p>
<dl> 
<dt>natint_bits</dt> 
<dd>The width, in bits, of the native integer data types.</dd> 
<dt>min_nint</dt> 
 
<dt>min_natint</dt> 
<dd>The minimum representable value in either representation. This is -2^(natint_bits - 1).</dd> 
<dt>max_nint</dt> 
 
<dt>max_natint</dt> 
<dd>The maximum representable value in either representation. This is 2^natint_bits - 1.</dd> 
<dt>min_sint</dt> 
 
<dt>min_signed_natint</dt> 
<dd>The minimum representable value in the signed representation. This is -2^(natint_bits - 1).</dd> 
<dt>max_sint</dt> 
 
<dt>max_signed_natint</dt> 
<dd>The maximum representable value in the signed representation. This is 2^(natint_bits - 1) - 1.</dd> 
<dt>min_uint</dt> 
 
<dt>min_unsigned_natint</dt> 
<dd>The minimum representable value in the unsigned representation. This is zero.</dd> 
<dt>max_uint</dt> 
 
<dt>max_unsigned_natint</dt> 
<dd>The maximum representable value in the unsigned representation. This is 2^natint_bits - 1.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>Each &quot;nint_&quot;, &quot;sint_&quot;, or &quot;uint_&quot; function operates on one of the three integer formats. &quot;nint_&quot; functions operate on Perl's union of signed and unsigned; &quot;sint_&quot; functions operate on signed integers; and &quot;uint_&quot; functions operate on unsigned integers. Except where indicated otherwise, the function returns a value of its primary type.</p>
<p>Parameters <i>A</i>, <i>B</i>, and <i>C</i>, where present, must be numbers of the appropriate type: specifically, with a numerical value that can be represented in that type. If there are multiple flavours of zero, due to floating point funkiness, all zeroes are treated the same. Parameters with other names have other requirements, explained with each function.</p>
<p>The functions attempt to detect unsuitable arguments, and &quot;die&quot; if an invalid argument is detected, but they can't notice some kinds of incorrect argument. Generally, it is the caller's responsibility to provide a sane numerical argument, and supplying an invalid argument will cause mayhem. Only the numeric value of plain scalar arguments is used; the string value is completely ignored, so dualvars are not a problem.</p> <h3>Canonicalisation and classification</h3>
<p>These are basic glue functions.</p>
<dl> 
<dt>nint(A)</dt> 
 
<dt>sint(A)</dt> 
 
<dt>uint(A)</dt> 
<dd>These functions each take an argument in a specific integer format and return its numerical value. This is the argument canonicalisation that is performed by all of the functions in this module, presented in isolation.</dd> 
<dt>nint_is_sint(A)</dt> 
<dd>Takes a native integer of either type. Returns a truth value indicating whether this value can be exactly represented as a signed native integer.</dd> 
<dt>nint_is_uint(A)</dt> 
<dd>Takes a native integer of either type. Returns a truth value indicating whether this value can be exactly represented as an unsigned native integer.</dd>
</dl> <h3>Arithmetic</h3>
<p>These functions operate on numerical values rather than just bit patterns. They will all &quot;die&quot; if the true numerical result doesn't fit into the result format, rather than give a wrong answer.</p>
<dl> 
<dt>nint_sgn(A)</dt> 
 
<dt>sint_sgn(A)</dt> 
 
<dt>uint_sgn(A)</dt> 
<dd>Returns +1 if the argument is positive, 0 if the argument is zero, or -1 if the argument is negative.</dd> 
<dt>nint_abs(A)</dt> 
 
<dt>sint_abs(A)</dt> 
 
<dt>uint_abs(A)</dt> 
<dd>Absolute value (magnitude, discarding sign).</dd> 
<dt>nint_cmp(A, B)</dt> 
 
<dt>sint_cmp(A, B)</dt> 
 
<dt>uint_cmp(A, B)</dt> 
<dd>Arithmetic comparison. Returns -1, 0, or +1, indicating whether A is less than, equal to, or greater than B.</dd> 
<dt>nint_min(A, B)</dt> 
 
<dt>sint_min(A, B)</dt> 
 
<dt>uint_min(A, B)</dt> 
<dd>Arithmetic minimum. Returns the arithmetically lesser of the two arguments.</dd> 
<dt>nint_max(A, B)</dt> 
 
<dt>sint_max(A, B)</dt> 
 
<dt>uint_max(A, B)</dt> 
<dd>Arithmetic maximum. Returns the arithmetically greater of the two arguments.</dd> 
<dt>nint_neg(A)</dt> 
 
<dt>sint_neg(A)</dt> 
 
<dt>uint_neg(A)</dt> 
<dd>Negation: returns -A.</dd> 
<dt>nint_add(A, B)</dt> 
 
<dt>sint_add(A, B)</dt> 
 
<dt>uint_add(A, B)</dt> 
<dd>Addition: returns A + B.</dd> 
<dt>nint_sub(A, B)</dt> 
 
<dt>sint_sub(A, B)</dt> 
 
<dt>uint_sub(A, B)</dt> 
<dd>Subtraction: returns A - B.</dd>
</dl> <h3>Bit shifting</h3>
<p>These functions all operate on the bit patterns representing integers, mostly ignoring the numerical values represented. In most cases the results for particular numerical arguments are influenced by the word size, because that determines where a bit being left-shifted will drop off the end of the word and where a bit will be shifted in during a rightward shift.</p>
<p>With the exception of rightward shifts (see below), each pair of functions performs exactly the same operations on the bit sequences. There inevitably can't be any functions here that operate on Perl's union of signed and unsigned; you must choose, by which function you call, which type the result is to be tagged as.</p>
<dl> 
<dt>sint_shl(A, DIST)</dt> 
 
<dt>uint_shl(A, DIST)</dt> 
<dd>Bitwise left shift (towards more-significant bits). <i>DIST</i> is the distance to shift, in bits, and must be an integer in the range [0, natint_bits). Zeroes are shifted in from the right.</dd> 
<dt>sint_shr(A, DIST)</dt> 
 
<dt>uint_shr(A, DIST)</dt> 
<dd>Bitwise right shift (towards less-significant bits). <i>DIST</i> is the distance to shift, in bits, and must be an integer in the range [0, natint_bits). <p>When performing an unsigned right shift, zeroes are shifted in from the left. A signed right shift is different: the sign bit gets duplicated, so right-shifting a negative number always gives a negative result.</p> </dd> 
<dt>sint_rol(A, DIST)</dt> 
 
<dt>uint_rol(A, DIST)</dt> 
<dd>Bitwise left rotation (towards more-significant bits, with the most-significant bit wrapping round to the least-significant bit). <i>DIST</i> is the distance to rotate, in bits, and must be an integer in the range [0, natint_bits).</dd> 
<dt>sint_ror(A, DIST)</dt> 
 
<dt>uint_ror(A, DIST)</dt> 
<dd>Bitwise right rotation (towards less-significant bits, with the least-significant bit wrapping round to the most-significant bit). <i>DIST</i> is the distance to rotate, in bits, and must be an integer in the range [0, natint_bits).</dd>
</dl> <h3>Format conversion</h3>
<p>These functions convert between the various native integer formats by reinterpreting the bit patterns used to represent the integers. The bit pattern remains unchanged; its meaning changes, and so the numerical value changes. Perl scalars preserve the numerical value, rather than just the bit pattern, so from the Perl point of view these are functions that change numbers into other numbers.</p>
<dl> 
<dt>nint_bits_as_sint(A)</dt> 
<dd>Converts a native integer of either type to a signed integer, by reinterpreting the bits. The most-significant bit (whether a sign bit or not) becomes a sign bit.</dd> 
<dt>nint_bits_as_uint(A)</dt> 
<dd>Converts a native integer of either type to an unsigned integer, by reinterpreting the bits. The most-significant bit (whether a sign bit or not) becomes an ordinary most-significant bit.</dd> 
<dt>sint_bits_as_uint(A)</dt> 
<dd>Converts a signed integer to an unsigned integer, by reinterpreting the bits. The sign bit becomes an ordinary most-significant bit.</dd> 
<dt>uint_bits_as_sint(A)</dt> 
<dd>Converts an unsigned integer to a signed integer, by reinterpreting the bits. The most-significant bit becomes a sign bit.</dd>
</dl> <h3>Bitwise operations</h3>
<p>These functions all operate on the bit patterns representing integers, completely ignoring the numerical values represented. They are mostly not influenced by the word size, in the sense that they will produce the same numerical result for the same numerical arguments regardless of word size. However, a few are affected by the word size: those on unsigned operands that return a non-zero result if given zero arguments.</p>
<p>Each pair of functions performs exactly the same operations on the bit sequences. There inevitably can't be any functions here that operate on Perl's union of signed and unsigned; you must choose, by which function you call, which type the result is to be tagged as.</p>
<dl> 
<dt>sint_not(A)</dt> 
 
<dt>uint_not(A)</dt> 
<dd>Bitwise complement (NOT).</dd> 
<dt>sint_and(A, B)</dt> 
 
<dt>uint_and(A, B)</dt> 
<dd>Bitwise conjunction (AND).</dd> 
<dt>sint_nand(A, B)</dt> 
 
<dt>uint_nand(A, B)</dt> 
<dd>Bitwise inverted conjunction (NAND).</dd> 
<dt>sint_andn(A, B)</dt> 
 
<dt>uint_andn(A, B)</dt> 
<dd>Bitwise conjunction with inverted argument (A AND (NOT B)).</dd> 
<dt>sint_or(A, B)</dt> 
 
<dt>uint_or(A, B)</dt> 
<dd>Bitwise disjunction (OR).</dd> 
<dt>sint_nor(A, B)</dt> 
 
<dt>uint_nor(A, B)</dt> 
<dd>Bitwise inverted disjunction (NOR).</dd> 
<dt>sint_orn(A, B)</dt> 
 
<dt>uint_orn(A, B)</dt> 
<dd>Bitwise disjunction with inverted argument (A OR (NOT B)).</dd> 
<dt>sint_xor(A, B)</dt> 
 
<dt>uint_xor(A, B)</dt> 
<dd>Bitwise symmetric difference (XOR).</dd> 
<dt>sint_nxor(A, B)</dt> 
 
<dt>uint_nxor(A, B)</dt> 
<dd>Bitwise symmetric similarity (NXOR).</dd> 
<dt>sint_mux(A, B, C)</dt> 
 
<dt>uint_mux(A, B, C)</dt> 
<dd>Bitwise multiplex. The output has a bit from B wherever A has a 1 bit, and a bit from C wherever A has a 0 bit. That is, the result is (A AND B) OR ((NOT A) AND C).</dd>
</dl> <h3>Machine arithmetic</h3>
<p>These functions perform arithmetic operations that are inherently influenced by the word size. They always produce a well-defined output if given valid inputs. There inevitably can't be any functions here that operate on Perl's union of signed and unsigned; you must choose, by which function you call, which type the result is to be tagged as.</p>
<dl> 
<dt>sint_madd(A, B)</dt> 
 
<dt>uint_madd(A, B)</dt> 
<dd>Modular addition. The result for unsigned addition is (A + B) mod 2^natint_bits. The signed version behaves similarly, but with a different result range.</dd> 
<dt>sint_msub(A, B)</dt> 
 
<dt>uint_msub(A, B)</dt> 
<dd>Modular subtraction. The result for unsigned subtraction is (A - B) mod 2^natint_bits. The signed version behaves similarly, but with a different result range.</dd> 
<dt>sint_cadd(A, B, CARRY_IN)</dt> 
 
<dt>uint_cadd(A, B, CARRY_IN)</dt> 
<dd>Addition with carry. Two word arguments (A and B) and an input carry bit (CARRY_IN, which must have the value 0 or 1) are all added together. Returns a list of two items: an output carry and an output word (of the same signedness as the inputs). Precisely, the output list (CARRY_OUT, R) is such that CARRY_OUT*2^natint_bits + R = A + B + CARRY_IN.</dd> 
<dt>sint_csub(A, B, CARRY_IN)</dt> 
 
<dt>uint_csub(A, B, CARRY_IN)</dt> 
<dd>Subtraction with carry (borrow). The second word argument (B) and an input carry bit (CARRY_IN, which must have the value 0 or 1) are subtracted from the first word argument (A). Returns a list of two items: an output carry and an output word (of the same signedness as the inputs). Precisely, the output list (CARRY_OUT, R) is such that R - CARRY_OUT*2^natint_bits = A - B - CARRY_IN.</dd> 
<dt>sint_sadd(A, B)</dt> 
 
<dt>uint_sadd(A, B)</dt> 
<dd>Saturating addition. The result is A + B if that will fit into the result format, otherwise the minimum or maximum value of the result format is returned depending on the direction in which the addition overflowed.</dd> 
<dt>sint_ssub(A, B)</dt> 
 
<dt>uint_ssub(A, B)</dt> 
<dd>Saturating subtraction. The result is A - B if that will fit into the result format, otherwise the minimum or maximum value of the result format is returned depending on the direction in which the subtraction overflowed.</dd>
</dl> <h3>String conversion</h3>
<dl> 
<dt>natint_hex(VALUE)</dt> 
<dd>VALUE must be a native integer value. The function encodes VALUE in hexadecimal, returning that representation as a string. Specifically, the output is of the form &quot;<i>s</i><b>0x</b><i>dddd</i>&quot;, where &quot;<i>s</i>&quot; is the sign and &quot;<i>dddd</i>&quot; is a sequence of hexadecimal digits.</dd> 
<dt>hex_natint(STRING)</dt> 
<dd>Generates and returns a native integer value from a string encoding it in hexadecimal. Specifically, the input format is &quot;[<i>s</i>][<b>0x</b>]<i>dddd</i>&quot;, where &quot;<i>s</i>&quot; is the sign and &quot;<i>dddd</i>&quot; is a sequence of one or more hexadecimal digits. The input is interpreted case insensitively. If the value given in the string cannot be exactly represented in the native integer type, the function &quot;die&quot;s. <p>The core Perl function &quot;hex&quot; (see &quot;hex&quot; in perlfunc) does a similar job to this function, but differs in several ways. Principally, &quot;hex&quot; doesn't handle negative values, and it gives the wrong answer for values that don't fit into the native integer type. In Perl 5.6 it also gives the wrong answer for values that don't fit into the native floating point type. It also doesn't enforce strict syntax on the input string.</p> </dd>
</dl> <h2>BUGS</h2>
<p>In Perl 5.6, when a native integer scalar is used in any arithmetic other than specifically integer arithmetic, it gets partially transformed into a floating point scalar. Even if its numerical value can be represented exactly in floating point, so that floating point arithmetic uses the correct numerical value, some operations are affected by the floatness. In particular, the stringification of the scalar doesn't necessarily represent its exact value if it is tagged as floating point.</p>
<p>Because of this transforming behaviour, if you need to stringify a native integer it is best to ensure that it doesn't get used in any non-integer arithmetic first. If an integer scalar must be used in standard Perl arithmetic, it may be copied first and the copy operated upon to avoid causing side effects on the original. If an integer scalar might have already been transformed, it can be cleaned by passing it through the canonicalisation function &quot;nint&quot;. The functions in this module all avoid modifying their arguments, and always return pristine integers.</p>
<p>Perl 5.8+ still internally modifies integer scalars in the same circumstances, but seems to have corrected all the misbehaviour that resulted from it.</p>
<p>Also in Perl 5.6, default Perl arithmetic doesn't necessarily work correctly on native integers. (This is part of the motivation for the myriad arithmetic functions in this module.) Default arithmetic here is strictly floating point, so if there are native integers that cannot be exactly represented in floating point then the arithmetic will approximate the values before operating on them. Perl 5.8+ attempts to use native integer operations where possible in its default arithmetic, but as of Perl 5.8.8 it doesn't always succeed. For reliable integer arithmetic, integer operations must still be requested explicitly.</p> <h2>SEE ALSO</h2>
<p>Data::Float, Scalar::Number, <b><a href="/docs/linux/man/1-perlnumber/">perlnumber</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p>
<p>Currently maintained by Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007, 2010, 2015, 2017, 2025 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
