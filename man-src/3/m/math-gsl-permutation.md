---
title: "Math::GSL::Permutation(3)"
name: "math-gsl-permutation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-permutation/"
description: "Math::GSL::Permutation – functions for creating and manipulating permutations"
---

<p>Math::GSL::Permutation – functions for creating and manipulating permutations</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::GSL::Permutation qw/:all/;
 my $permutation = Math::GSL::Permutation-&gt;new(30); # allocate and initialize a permutation of size 30
 my $length = $permutation-&gt;length; # returns the length of the permutation object, here it is 30
 gsl_permutation_swap($permutation-&gt;raw, 2,7);
 # the raw method is made to use the underlying permutation structure of the permutation object
 my $value = $permutation-&gt;get(2); # returns the third value (starting from 0) of the permutation
 my @values = $permutation-&gt;as_list; # returns all the values of the permutation
 my @set = $permutation-&gt;get([0,1,2,3]); # returns the four first values of the permutation</code></pre><h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>gsl_permutation_alloc($n) - return a newly allocated permutation of size $n</dt> 
 
<dt>gsl_permutation_calloc($n) - return a newly allocated permutation of size $n which is initialized to the identity</dt> 
 
<dt>gsl_permutation_init($p) - initialize the permutation $p to the identity i.e. (0,1,2, ..., n-1)</dt> 
 
<dt>gsl_permutation_free($p) - free all the memory use by the permutaion $p</dt> 
 
<dt>gsl_permutation_memcpy($dest, $src) - copy the permutation $src into the permutation $dest, the two permutations must have the same length and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_fread($stream, $p) - This function reads into the permutation $p from the open stream $stream (opened with the gsl_fopen function from the Math::GSL module) in binary format. The permutation $p must be preallocated with the correct length since the function uses the size of $p to determine how many bytes to read. The function returns 1 if there was a problem reading from the file. The data is assumed to have been written in the native binary format on the same architecture.</dt> 
 
<dt>gsl_permutation_fwrite($stream, $p) - This function writes the elements of the permutation $p to the stream $stream (opened with the gsl_fopen function from the Math::GSL module) in binary format. The function returns 1 if there was a problem writing to the file. Since the data is written in the native binary format it may not be portable between different architectures.</dt> 
 
<dt>gsl_permutation_fscanf($stream, $p) - This function reads formatted data from the stream $stream (opened with the gsl_fopen function from the Math::GSL module) into the permutation $p. The permutation $p must be preallocated with the correct length since the function uses the size of $p to determine how many numbers to read. The function returns 1 if there was a problem reading from the file.</dt> 
 
<dt>gsl_permutation_fprintf($stream, $p, $format) - This function writes the elements of the permutation $p line-by-line to the stream $stream (opened with the gsl_fopen function from the Math::GSL module) using the format specifier $format, which should be suitable. &quot;%zu\n&quot; is a suitable format. The function returns 1 if there was a problem writing to the file.</dt> 
 
<dt>gsl_permutation_size($p) - return the size of the permutation $p</dt> 
 
<dt>gsl_permutation_data</dt> 
 
<dt>gsl_permutation_get($p, $i) - return the $i-th element of the permutation $p, return 0 if $i is outside the range of 0 to n-1</dt> 
 
<dt>gsl_permutation_swap($p, $i, $j) - exchange the $i-th position and the $j-th position of the permutation $p and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_valid($p) - return 0 if the permutation $p is valid (if the n elements contain each of the numbers 0 to n-1 once and only once), 1 otherwise</dt> 
 
<dt>gsl_permutation_reverse($p) - reverse the elements of the permutation $p</dt> 
 
<dt>gsl_permutation_inverse($inv, $p) - compute the inverse of the permutation $p, storing it in $inv and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_next($p) - advance the permutation $p to the next permutation in lexicographic order and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_prev($p) - step backward from the permutation $p to the previous permutation in lexicographic order and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_mul($p, $pa, $pb) - combine the two permutation $pa and $pb into a single permutation $p and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_linear_to_canonical($q, $p) - compute the canonical form the permutation $p and store it in $q and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_canonical_to_linear($p, $q) - convert a canonical permutation $q back into linear form and store it in $p and return 0 if the operation succeeded, 1 otherwise</dt> 
 
<dt>gsl_permutation_inversions($p) - return the number of inversions in the permutation $p</dt> 
 
<dt>gsl_permutation_linear_cycles($p) - return the number of cycles in the permutation $p, given a linear form</dt> 
 
<dt>gsl_permute_vector_int_inversegsl_permutation_canonical_cycles($p) - return the number of cycles in the permutation $p, given a canonical form</dt> 
 
<dt>gsl_permute</dt> 
 
<dt>gsl_permute_inverse</dt> 
 
<dt>gsl_permute_int</dt> 
 
<dt>gsl_permute_int_inverse</dt> 
 
<dt>gsl_permute_vector</dt> 
 
<dt>gsl_permute_vector_inverse</dt> 
 
<dt>gsl_permute_vector_int</dt> 

</dl>

<pre> You have to add the functions you want to use inside the qw/put_function_here/ with spaces between each function.
 You can also write use Math::GSL::CDF qw/:all/ to use all available functions of the module.
 Other tags are also available, here is a complete list of all tags for this module.
For more information on the functions, we refer you to the GSL official documentation:
L&lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;
</pre> <h2>EXAMPLES</h2>
<pre> use Math::GSL::Permutation qw/:all/;
 $p-&gt;{permutation} = gsl_permutation_calloc(5);
 print &quot;The permutation contains [&quot;;
 map { print gsl_permutation_get($p-&gt;{permutation}, $_) . &quot;, &quot; } (0..3);
 print gsl_permutation_get($p-&gt;{permutation}, 4);
 print &quot;] \n&quot;;
 print &quot;We'll then swap the first and last elements of the permutation...\n&quot;;
 gsl_permutation_swap($p-&gt;{permutation}, 0, 4);
 print &quot;The permutation now contains [&quot;;
 map { print gsl_permutation_get($p-&gt;{permutation},$_) . &quot;, &quot; } (0..3);
 print gsl_permutation_get($p-&gt;{permutation}, 4);
 print &quot;] \n&quot;;
 use Math::GSL::Permutation qw/:all/;
 use Math::GSL::Vector qw/:all/;
 my $p-&gt;{permutation} = gsl_permutation_calloc(6);
 gsl_permutation_init($p-&gt;{permutation});
 gsl_permutation_swap($p-&gt;{permutation}, 0, 1);
 print &quot;The permutation has his first and second elements swapped : [&quot;;
 map { print gsl_permutation_get($p-&gt;{permutation}, $_) . &quot;,&quot; } (0..4);
 print gsl_permutation_get($p-&gt;{permutation}, 5) . &quot;] \n&quot;;
 my $vec-&gt;{vector} = gsl_vector_alloc(6);
 map { gsl_vector_set($vec-&gt;{vector}, $_, $_) } (0..5);
 print &quot;We will now apply the permutation to this vector : [&quot;;
 map { print gsl_vector_get($vec-&gt;{vector}, $_) . &quot;,&quot; } (0..4);
 print gsl_vector_get($vec-&gt;{vector}, 5) . &quot;] \n&quot;;
 gsl_permute_vector($p-&gt;{permutation}, $vec-&gt;{vector});
 print &quot;The vector is now : [&quot;;
 map { print gsl_vector_get($vec-&gt;{vector}, $_) . &quot;,&quot; } (0..4);
 print gsl_vector_get($vec-&gt;{vector}, 5) . &quot;] \n&quot;;
</pre> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
