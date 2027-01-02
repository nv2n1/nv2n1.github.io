---
title: "Math::GSL::QRNG(3)"
name: "math-gsl-qrng"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-qrng/"
description: "Math::GSL::QRNG – Quasi-random number generators"
---

<p>Math::GSL::QRNG – Quasi-random number generators</p> <h2>SYNOPSIS</h2>
<pre><code>    # use OO approach
    use Math::GSL::QRNG;
    my $QRNG = Math::GSL::QRNG::Sobol-&gt;new(2);
    my @samples = $QRNG-&gt;get();
    # use GSL interface
    use Math::GSL::QRNG qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>This module interfaces with GNU Scientific Library quasi-random number generators (QRNG).</p> <h2>OO Interface</h2>
<p>The OO Interface described in this documentation is available to all different subclasses, namely:</p>
<dl> 
<dt>Math::GSL::QRNG::Sobol</dt> 
 
<dt>Math::GSL::QRNG::Niederreiter2</dt> 
 
<dt>Math::GSL::QRNG::Halton</dt> 
 
<dt>Math::GSL::QRNG::ReverseHalton</dt> 

</dl> <h3>reinit</h3>
<p>Reinitializes the generator to its starting point. Note that quasi-random sequences do not use a seed and always produce the same set of values.</p>

<pre>        $qrng-&gt;reinit();
</pre> <h3>get</h3>
<p>Retrieves the next point from the sequence generator. Returns &quot;undef&quot; on error.</p>

<pre>        my @points = $qrng-&gt;get();
</pre> <h3>name</h3>
<p>Retrieves the QRNG name.</p>

<pre>    my $name = $qrng-&gt;name();
</pre> <h3>state_size</h3>
<p>Returns the size of the QRNG state.</p> <h3>clone</h3>
<p>Returns an exact copy of the current QRNG.</p> <h2>GSL API</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>&quot;gsl_qrng_alloc($T, $n)&quot; - This function returns a pointer to a newly-created instance of a quasi-random sequence generator of type $T and dimension $d. The type $T must be one of the constants included in this module.</dt> 
 
<dt>gsl_qrng_clone($q) - This function returns a pointer to a newly created generator which is an exact copy of the generator $q.</dt> 
 
<dt>&quot;gsl_qrng_memcpy($dest, $src)&quot; - This function copies the quasi-random sequence generator $src into the pre-existing generator $dest, making $dest into an exact copy of $src. The two generators must be of the same type.</dt> 
 
<dt>gsl_qrng_free($q) - This function frees all the memory associated with the generator $q. Don't call this function explicitly. It will be called automatically in DESTROY.</dt> 
 
<dt>gsl_qrng_init($q) - This function reinitializes the generator $q to its starting point. Note that quasi-random sequences do not use a seed and always produce the same set of values.</dt> 
 
<dt>gsl_qrng_name($q) - This function returns a pointer to the name of the generator $q.</dt> 
 
<dt>gsl_qrng_size($q) - This function returns the size of the state of generator r from the generator $q. You can use this information to access the state directly.</dt> 
 
<dt>gsl_qrng_state($q) - This function returns a pointer to the state of generator r from the generator $q. You can use this information to access the state directly.</dt> 
 
<dt>&quot;gsl_qrng_get&quot;</dt> 

</dl>
<p>This module also contains the following constants :</p>
<dl> 
<dt>$gsl_qrng_niederreiter_2</dt> 
 
<dt>$gsl_qrng_sobol</dt> 
 
<dt>$gsl_qrng_halton</dt> 
 
<dt>$gsl_qrng_reversehalton</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p>  <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; Thierry Moisan &lt;thierry.moisan@gmail.com&gt; Alberto Simões &lt;ambs@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
