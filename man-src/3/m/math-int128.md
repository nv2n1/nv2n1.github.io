---
title: "Math::Int128(3)"
name: "math-int128"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-int128/"
description: "Math::Int128 – Manipulate 128 bits integers in Perl"
---

<p>Math::Int128 – Manipulate 128 bits integers in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Int128 qw(int128);
  my $i = int128(1);
  my $j = $i &lt;&lt; 100;
  my $k = int128("1234567890123456789000000");
  print($i + $j * 1000000);</code></pre><h2>DESCRIPTION</h2>
<p>This module adds support for 128 bit integers, signed and unsigned, to Perl.</p>
<p>In order to compile this module, your compiler must support one of either the &quot;__int128&quot; or &quot;int __attribute__ ((__mode__ (TI)))&quot; types. Both GCC and Clang have supported one or the other type for some time, but they may only do so on 64-bit platforms.</p> <h3>OSX Caveat</h3>
<p>On OSX, the system Perl is compiled with both the &quot;-arch x86_64&quot; and &quot;-arch i386&quot; flags. When building this module with a Perl like this, we strip the &quot;-arch i386&quot; flag out, meaning it is only compiled for the 64-bit architecture. Attempting to use this module while running in 32-bit mode may lead to brokenness. It's also possible that this will cause other problems that we cannot foresee.</p>
<p>Note that if you have built your own non-multiarch Perl on OSX then this will not be an issue.</p> <h2>API</h2>
<p>See Math::Int64. This module provides a similar set of functions, just &quot;s/64/128/g&quot; ;-)</p>
<p>Besides that, as object allocation and destruction has been found to be a bottleneck, an alternative set of operations that use their first argument as the output (instead of the return value) is also provided.</p>
<p>They are as follows:</p>

<pre>  int128_inc int128_dec int128_add int128_sub int128_mul int128_pow
  int128_div int128_mod int128_divmod int128_and int128_or int128_xor
  int128_left int128_right int128_not int128_neg
</pre>
<p>and the corresponding &quot;uint128&quot; versions.</p>
<p>For instance:</p>

<pre>  my $a = int128(&quot;1299472960684039584764953&quot;);
  my $b = int128(&quot;-2849503498690387383748&quot;);
  my $ret = int128();
  int128_mul($ret, $a, $b);
  int128_inc($ret, $ret); # $ret = $ret + 1
  int128_add($ret, $ret, &quot;12826738463&quot;);
  say $ret;
</pre>
<p>&quot;int128_divmod&quot; returns both the result of the division and the remainder:</p>

<pre>  my $ret = int128();
  my $rem = int128();
  int128_divmod($ret, $rem, $a, $b);
</pre> <h2>C API</h2>
<p>The module provides a C API that allows one to wrap/unwrap int128_t and uint128_t values from other modules written in C/XS.</p>
<p>It is identical to that provided by Math::Int64 so read the documentation there in order to know how to use it.</p> <h2>TODO</h2>
<p>Support more operations as log2, pow, etc.</p> <h2>BUGS AND SUPPORT</h2>
<p>The C API feature is experimental.</p>
<p>This module requires 128bit integer support from the C compiler. Currently only gcc 4.4 and later are supported. If you have a different compiler that also supports 128bit integers get in touch with me in order to have it supported.</p>
<p>You can send me bug reports by email to the address that appears below or use the CPAN RT bug tracking system available at &lt;http://rt.cpan.org&gt;.</p>
<p>The source for the development version of the module is hosted at GitHub: &lt;https://github.com/salva/p5-Math-Int128&gt;.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p> <h2>SEE ALSO</h2>
<p>Math::Int64, Math::GMP, Math::GMPn.</p>
<p>&lt;http://perlmonks.org/?node_id=886488&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2007, 2009, 2011-2015 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>Copyright © 2014-2015 by Dave Rolsky</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
