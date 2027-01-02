---
title: "Math::GSL::Multiset(3)"
name: "math-gsl-multiset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-multiset/"
description: "Math::GSL::Multiset – Multisets manipulation"
---

<p>Math::GSL::Multiset – Multisets manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Multiset qw/:all/;
    my $ms = Math::GSL::Multiset-&gt;($n, $k);
    
    my $value = $ms-&gt;get(2);
    # compute next multiset
    $ms-&gt;next;
    # compute the previous multiset
    # clone a multiset
    my $other = $ms-&gt;clone();</code></pre><h2>DESCRIPTION</h2>
<p>A multiset c is represented by an array of k integers in the range 0 to n-1, where each value c_i may occur more than once. The multiset c corresponds to indices of k elements chosen from an n element vector with replacement. In mathematical terms, n is the cardinality of the multiset while k is the maximum multiplicity of any value.</p> <h3>Object Oriented API</h3>
<p>Handy Perl-style OO API for Multisets.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new multiset with parameters n, k and initializes it to the lexicographically first multiset element, i.e., 0 repeated k times.  <pre>    my $ms = Math::GSL::Multiset-&gt;($n, $k);
    </pre> </dd> 
<dt>&quot;init_first&quot;</dt> 
<dd>Initializes the multiset to the lexicographically first multiset element, i.e. 0 repeated k times.  <pre>    $ms-&gt;init_first;
    </pre> </dd> 
<dt>&quot;init_last&quot;</dt> 
<dd>Initializes the multiset c to the lexicographically last multiset element, i.e. n-1 repeated k times.  <pre>    $ms-&gt;init_last;
    </pre> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Returns the value of the i-th element of the multiset. If i lies outside the allowed range of 0 to k-1 then the error handler is invoked and 0 is returned.  <pre>    my $val = $ms-&gt;get($k-1);
    </pre> </dd> 
<dt>&quot;next&quot;</dt> 
<dd>Advances the multiset to the next multiset element in lexicographic order and returns GSL_SUCCESS. If no further multisets elements are available it returns GSL_FAILURE and leaves the multiset unmodified. Starting with the first multiset and repeatedly applying this function will iterate through all possible multisets of a given order.  <pre>    $ms-&gt;next();
    </pre> </dd> 
<dt>&quot;prev&quot;</dt> 
<dd> <pre>    $ms-&gt;prev();
    </pre> <p>Steps backwards from the multiset to the previous multiset element in lexicographic order, returning GSL_SUCCESS. If no previous multiset is available it returns GSL_FAILURE and leaves the multiset unmodified.</p> </dd> 
<dt>&quot;to_list&quot;</dt> 
<dd>Creates a Perl list of integers with the values from the multiset, starting at index 0 and ending at index $k-1.  <pre>    @data = $ms-&gt;to_list;
    </pre> </dd> 
<dt>&quot;clone&quot;</dt> 
<dd>Creates a new multiset with the same size, and same values.  <pre>    my $new = $ms-&gt;clone;
    </pre> </dd>
</dl> <h3>GSL API</h3>
<p>For reference on these methds, please consult the GSL documentation.</p>
<dl> 
<dt>&quot;gsl_multiset_calloc&quot;</dt> 
 
<dt>&quot;gsl_multiset_alloc&quot;</dt> 
 
<dt>&quot;gsl_multiset_init_first&quot;</dt> 
 
<dt>&quot;gsl_multiset_init_last&quot;</dt> 
 
<dt>&quot;gsl_multiset_free&quot;</dt> 
 
<dt>&quot;gsl_multiset_memcpy&quot;</dt> 
 
<dt>&quot;gsl_multiset_get&quot;</dt> 
 
<dt>&quot;gsl_multiset_n&quot;</dt> 
 
<dt>&quot;gsl_multiset_k&quot;</dt> 
 
<dt>&quot;gsl_multiset_data&quot;</dt> 
 
<dt>&quot;gsl_multiset_valid&quot;</dt> 
 
<dt>&quot;gsl_multiset_next&quot;</dt> 
 
<dt>&quot;gsl_multiset_prev&quot;</dt> 
 
<dt>&quot;gsl_multiset_fwrite&quot;</dt> 
 
<dt>&quot;gsl_multiset_fread&quot;</dt> 
 
<dt>&quot;gsl_multiset_fprintf&quot;</dt> 
 
<dt>&quot;gsl_multiset_fscanf&quot;</dt> 

</dl> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
