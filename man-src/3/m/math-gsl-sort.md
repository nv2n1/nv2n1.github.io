---
title: "Math::GSL::Sort(3)"
name: "math-gsl-sort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-sort/"
description: "Math::GSL::Sort – Functions for sorting data"
---

<p>Math::GSL::Sort – Functions for sorting data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Sort qw/:all/;
    my $x       = [ 2**15, 1.67, 20e5, -17, 6900, 1/3 , 42e-10 ];
    my $sorted  = gsl_sort($x, 1, $#$x+1 );
    my $numbers = [ map { rand(100) } (1..100) ];
    my ($status, $smallest10) = gsl_sort_smallest($array, 10, $x, 1, $#$x+1);</code></pre><h2>DESCRIPTION</h2>
<ul> <li>gsl_sort_vector($v) <p>This function sorts the elements of the vector $v into ascending numerical order.</p> </li> <li>gsl_sort_vector_index($p, $v) <p>This function indirectly sorts the elements of the vector $v into ascending order, storing the resulting permutation in $p. The elements of $p give the index of the vector element which would have been stored in that position if the vector had been sorted in place. The first element of $p gives the index of the least element in $v, and the last element of $p gives the index of the greatest element in $v. The vector $v is not changed.</p> </li> <li>gsl_sort_vector_smallest($array, $k, $vector) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the $k smallest elements of the vector $v. $k must be less than or equal to the length of the vector $v.</p> </li> <li>gsl_sort_vector_smallest_index($p, $k, $v) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the indices of the $k smallest elements of the vector $v. $p must be a prealocated array reference. This should be removed in further versions. $k must be less than or equal to the length of the vector $v.</p> </li> <li>gsl_sort_vector_largest($array, $k, $vector) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the $k largest elements of the vector $v. $k must be less than or equal to the length of the vector $v.</p> </li> <li>gsl_sort_vector_largest_index($p, $k, $v) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the indices of the $k largest elements of the vector $v. $p must be a prealocated array reference. This should be removed in further versions. $k must be less than or equal to the length of the vector $v.</p> </li> <li>gsl_sort($data, $stride, $n) <p>This function returns an array reference to the sorted $n elements of the array $data with stride $stride into ascending numerical order.</p> </li> <li>gsl_sort_index($p, $data, $stride, $n) <p>This function indirectly sorts the $n elements of the array $data with stride $stride into ascending order, outputting the permutation in the foram of an array. $p must be a prealocated array reference. This should be removed in further versions. The array $data is not changed.</p> </li> <li>gsl_sort_smallest($array, $k, $data, $stride, $n) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the $k smallest elements of the array $data, of size $n and stride $stride, in ascending numerical. The size $k of the subset must be less than or equal to $n. The data $src is not modified by this operation. $array must be a prealocated array reference. This should be removed in further versions.</p> </li> <li>gsl_sort_smallest_index($p, $k, $src, $stride, $n) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the indices of the $k smallest elements of the array $src, of size $n and stride $stride. The indices are chosen so that the corresponding data is in ascending numerical order. $k must be less than or equal to $n. The data $src is not modified by this operation. $p must be a prealocated array reference. This should be removed in further versions.</p> </li> <li>gsl_sort_largest($array, $k, $data, $stride, $n) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the $k largest elements of the array $data, of size $n and stride $stride, in ascending numerical. The size $k of the subset must be less than or equal to $n. The data $src is not modified by this operation. $array must be a prealocated array reference. This should be removed in further versions.</p> </li> <li>gsl_sort_largest_index($p, $k, $src, $stride, $n) <p>This function outputs 0 if the operation succeeded, 1 otherwise and then the indices of the $k largest elements of the array $src, of size $n and stride $stride. The indices are chosen so that the corresponding data is in ascending numerical order. $k must be less than or equal to $n. The data $src is not modified by this operation. $p must be a prealocated array reference. This should be removed in further versions.</p> </li>
</ul>

<pre> Here is a complete list of all tags for this module :
</pre>
<dl> 
<dt>all</dt> 
 
<dt>plain</dt> 
 
<dt>vector</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>PERFORMANCE</h2>
<p>In the source code of Math::GSL, the file &quot;examples/benchmark/sort&quot; compares the performance of <b>gsl_sort()</b> to Perl's builtin <b>sort()</b> function. Its first argument is the number of iterations and the second is the size of the array of numbers to sort. For example, to see a benchmark of 1000 iterations for arrays of size 50000 you would type</p>

<pre>    ./examples/benchmark/sort 1000 50000
</pre>
<p>Initial benchmarks indicate just slightly above a 2x performance increase over <b>sort()</b> for arrays of between 5000 and 50000 elements. This may mostly be due to the fact that <b>gsl_sort()</b> takes and returns a reference while <b>sort()</b> takes and returns a plain list.</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
