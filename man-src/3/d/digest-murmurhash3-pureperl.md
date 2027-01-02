---
title: "Digest::MurmurHash3::PurePerl(3)"
name: "digest-murmurhash3-pureperl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-murmurhash3-pureperl/"
description: "Digest::MurmurHash3::PurePerl – Pure perl implementation of MurmurHash3"
---

<p>Digest::MurmurHash3::PurePerl – Pure perl implementation of MurmurHash3</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use Digest::MurmurHash3::PurePerl;
  # Calculate hash value without seed
  my $hash = murmur32($data);
  my @hashes = murmur128($data);
  
  # Calculate hash value with seed
  $hash = murmur32($data, $seed);
  @hashes = murmur128($data, $seed);</code></pre><h2>DESCRIPTION</h2>
<p>Digest::MurmurHash3::PurePerl is pure perl implementation of MurmurHash3.</p> <h2>METHODS</h2> <h3>$h = murmur32($data [, $seed])</h3>
<p>Calculates 32-bit hash value.</p> <h3>($v1,$v2,$v3,v4) = murmur128($data [, $seed])</h3>
<p>Calculates 128-bit hash value.</p>
<p>It returns four element list of 32-bit integers.</p> <h2>SEE ALSO</h2>
<p>Digest::MurmurHash3</p> <h2>AUTHOR</h2>
<p>Hideaki Ohno &lt;hide.o.j55 {at} gmail.com&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
