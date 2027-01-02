---
title: "Crypt::DH::GMP(3)"
name: "crypt-dh-gmp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-dh-gmp/"
description: "Crypt::DH::GMP – Crypt::DH Using GMP Directly"
---

<p>Crypt::DH::GMP – Crypt::DH Using GMP Directly</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::DH::GMP;
  my $dh = Crypt::DH::GMP-&gt;new(p =&gt; $p, g =&gt; $g);
  my $val = $dh-&gt;compute_secret();
  # If you want compatibility with Crypt::DH (it uses Math::BigInt)
  # then use this flag
  # You /think/ you're using Crypt::DH, but...
  use Crypt::DH::GMP qw(-compat);
  my $dh = Crypt::DH-&gt;new(p =&gt; $p, g =&gt; $g);
  my $val = $dh-&gt;compute_secret();</code></pre><h2>DESCRIPTION</h2>
<p>Crypt::DH::GMP is a (somewhat) portable replacement to Crypt::DH, implemented mostly in C.</p> <h2>RATIONALE</h2>
<p>In the beginning, there was &quot;Crypt::DH&quot;. However, &quot;Crypt::DH&quot; suffers from a couple of problems:</p>
<dl> 
<dt>GMP/Pari libraries are almost always required</dt> 
<dd>&quot;Crypt::DH&quot; works with a plain &quot;Math::BigInt&quot;, but if you want to use it in production, you almost always need to install &quot;Math::BigInt::GMP&quot; or &quot;Math::BigInt::Pari&quot; because without them, the computation that is required by &quot;Crypt::DH&quot; makes the module pretty much unusable. <p>Because of this, &quot;Crypt::DH&quot; might as well make &quot;Math::BigInt::GMP&quot; a hard requirement.</p> </dd> 
<dt>Crypt::DH suffers from having Math::BigInt in between GMP</dt> 
<dd>With or without &quot;Math::BigInt::GMP&quot; or &quot;Math::BigInt::Pari&quot;, &quot;Crypt::DH&quot; makes several round trip conversions between Perl scalars, Math::BigInt objects, and finally its C representation (if GMP/Pari are installed). <p>Instantiating an object comes with a relatively high cost, and if you make many computations in one go, your program will suffer dramatically because of this.</p> </dd>
</dl>
<p>These problems quickly become apparent when you use modules such as &quot;Net::OpenID::Consumer&quot;, which requires to make a few calls to &quot;Crypt::DH&quot;.</p>
<p>&quot;Crypt::DH::GMP&quot; attempts to alleviate these problems by providing a &quot;Crypt::DH&quot;-compatible layer, which, instead of doing calculations via Math::BigInt, directly works with libgmp in C.</p>
<p>This means that we've essentially eliminated 2 call stacks worth of expensive Perl method calls and we also only load 1 (Crypt::DH::GMP) module instead of 3 (Crypt::DH + Math::BigInt + Math::BigInt::GMP).</p>
<p>These add up to a fairly significant increase in performance.</p> <h2>COMPATIBILITY WITH Crypt::DH</h2>
<p>Crypt::DH::GMP absolutely refuses to consider using anything other than strings as its parameters and/or return values therefore if you would like to use Math::BigInt objects as your return values, you can not use Crypt::DH::GMP directly. Instead, you need to be explicit about it:</p>

<pre>  use Crypt::DH;
  use Crypt::DH::GMP qw(-compat); # must be loaded AFTER Crypt::DH
</pre>
<p>Specifying -compat invokes a very nasty hack that overwrites Crypt::DH's symbol table -- this then forces Crypt::DH users to use Crypt::DH::GMP instead, even if you are writing</p>

<pre>  my $dh = Crypt::DH-&gt;new(...);
  $dh-&gt;compute_key();
</pre> <h2>BENCHMARK</h2>
<p>By NO MEANS is this an exhaustive benchmark, but here's what I get on my MacBook (OS X 10.5.8, 2.4 GHz Core 2 Duo, 4GB RAM)</p>

<pre>  Benchmarking instatiation cost...
         Rate   pp  gmp
  pp   9488/s   -- -79%
  gmp 45455/s 379%   --
  Benchmarking key generation cost...
        Rate gmp  pp
  gmp 6.46/s  -- -0%
  pp  6.46/s  0%  --
  Benchmarking compute_key cost...
          Rate    pp   gmp
  pp   12925/s    --  -96%
  gmp 365854/s 2730%    --
</pre> <h2>METHODS</h2> <h3>new</h3> <h3>p</h3> <h3>g</h3> <h3>compute_key</h3> <h3>compute_secret</h3> <h3>generate_keys</h3> <h3>pub_key</h3> <h3>priv_key</h3> <h3>compute_key_twoc</h3>
<p>Computes the key, and returns a string that is byte-padded two's compliment in binary form.</p> <h3>pub_key_twoc</h3>
<p>Returns the pub_key as a string that is byte-padded two's compliment in binary form.</p> <h3>clone</h3> <h2>AUTHOR</h2>
<p>Daisuke Maki &quot;&lt;daisuke@endeworks.jp&gt;&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
