---
title: "Array::RefElem(3)"
name: "array-refelem"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-refelem/"
description: "Array::RefElem – Set up array elements as aliases"
---

<p>Array::RefElem – Set up array elements as aliases</p> <h2>SYNOPSIS</h2>
<pre><code> use Array::RefElem qw(av_store av_push hv_store);
 av_store(@a, 1, $a);
 av_push(@a, $a);
 hv_store(%h, $key, $a);</code></pre><h2>DESCRIPTION</h2>
<p>This module gives direct access to some of the internal Perl routines that let you store things in arrays and hashes. The following functions are available:</p>
<dl> 
<dt>av_store(@array, $index, $value)</dt> 
<dd>Stores $value in @array at the specified $index. After executing this call, $array[$index] and $value denote the same thing.</dd> 
<dt>av_push(@array, $value)</dt> 
<dd>Pushes $value onto the @array. After executing this call, $array[-1] and $value denote the same thing.</dd> 
<dt>hv_store(%hash, $key, $value);</dt> 
<dd>Stores $value in the %hash with the given $key. After executing this call, $hash{$key} and $value denote the same thing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>perlguts</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
