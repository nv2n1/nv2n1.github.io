---
title: "Math::GSL::DHT(3)"
name: "math-gsl-dht"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-dht/"
description: "Math::GSL::DHT – Discrete Hankel Transforms"
---

<p><br/>
__END__</p><h2>NAME</h2>
<p>Math::GSL::DHT - Discrete Hankel Transforms</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::DHT qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>gsl_dht_alloc($size) - This function allocates a Discrete Hankel transform object of size $size.</dt> 
 
<dt>&quot;gsl_dht_new($size, $nu, $xmax)&quot; - This function allocates a Discrete Hankel transform object of size $size and initializes it for the given values of $nu and $xmax.</dt> 
 
<dt>&quot;gsl_dht_init($t, $nu, $xmax)&quot; - This function initializes the transform $t for the given values of $nu and $xmax.</dt> 
 
<dt>&quot;gsl_dht_x_sample($t, $n)&quot; - This function returns the value of the $n-th sample point in the unit interval, (j_{\nu,n+1}/j_{\nu,M}) X. These are the points where the function f(t) is assumed to be sampled.</dt> 
 
<dt>&quot;gsl_dht_k_sample($t, $n)&quot; - This function returns the value of the $n-th sample point in &quot;k-space&quot;, j_{\nu,n+1}/X.</dt> 
 
<dt>gsl_dht_free($t) - This function frees the transform $t.</dt> 
 
<dt>&quot;gsl_dht_apply&quot;</dt> 

</dl>  <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
