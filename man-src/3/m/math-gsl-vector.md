---
title: "Math::GSL::Vector(3)"
name: "math-gsl-vector"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-vector/"
description: "Math::GSL::Vector – Functions concerning vectors"
---

<p>Math::GSL::Vector – Functions concerning vectors</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Vector qw/:all/;
    my $vec1 = Math::GSL::Vector-&gt;new([1, 7, 94, 15 ]);
    my $vec2 = $vec1 * 5;
    my $vec3 = Math::GSL::Vector&gt;new(10);   # 10 element zero vector
    my $vec4 = $vec1 + $vec2;
    # set the element at index 1 to 9
    # and the element at index 3 to 8
    $vec3-&gt;set([ 1, 3 ], [ 9, 8 ]);
    my @vec = $vec2-&gt;as_list;               # return elements as Perl list
    my $dot_product = $vec1 * $vec2;
    my $length      = $vec2-&gt;length;
    my $first       = $vec1-&gt;get(0);
    # access raw GSL object to call low-level functions
    my $raw         = $vec1-&gt;raw;
    my $element     = gsl_vector_get($raw, 2);</code></pre><h2>Objected Oriented Interface to GSL Math::GSL::Vector</h2> <h3>Math::GSL::Vector-&gt;<b>new()</b></h3>
<p>Creates a new Vector of the given size.</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new(3);
</pre>
<p>You can also create and set directly the values of the vector like this :</p>

<pre>   my $vector = Math::GSL::Vector-&gt;new([2,4,1]);
</pre> <h3><b>raw()</b></h3>
<p>Get the underlying GSL vector object created by SWIG, useful for using gsl_vector_* functions which do not have an OO counterpart.</p>

<pre>    my $vector    = Math::GSL::Vector-&gt;new(3);
    my $gsl_vector = $vector-&gt;raw;
    my $stuff      = gsl_vector_get($gsl_vector, 1);
</pre> <h3><b>swap()</b></h3>
<p>Exchanges the values in the vectors $v with $w by copying.</p>

<pre>    my $v = Math::GSL::Vector-&gt;new([1..5]);
    my $w = Math::GSL::Vector-&gt;new([3..7]);
    $v-&gt;swap( $w );
</pre> <h3><b>reverse()</b></h3>
<p>Reverse the elements in the vector.</p>

<pre>    $v-&gt;reverse;
</pre> <h3><b>min()</b></h3>
<p>Returns the minimum value contained in the vector.</p>

<pre>   my $vector = Math::GSL::Vector-&gt;new([2,4,1]);
   my $minimum = $vector-&gt;min;
</pre> <h3><b>max()</b></h3>
<p>Returns the minimum value contained in the vector.</p>

<pre>   my $vector = Math::GSL::Vector-&gt;new([2,4,1]);
   my $maximum = $vector-&gt;max;
</pre> <h3><b>length()</b></h3>
<p>Returns the number of elements contained in the vector.</p>

<pre>   my $vector = Math::GSL::Vector-&gt;new([2,4,1]);
   my $length = $vector-&gt;length;
</pre> <h3>$v-&gt;norm($p)</h3>
<p>Returns the p-norm of $v, which defaults to the Euclidean (p=2) norm when no argument is given.</p>

<pre>    my $euclidean_distance = $v-&gt;norm;
</pre> <h3>normalize($p)</h3>
<p>Divide each element of a vector by its norm, hence creating a unit vector. Returns the vector for chaining. If you just want the value of the norm without changing the vector, use norm(). The default value for $p is 2, which gives the familiar Euclidean distance norm.</p>

<pre>    my $unit_vector = $vector-&gt;normalize(2);
</pre>
<p>is the same as</p>

<pre>    my $unit_vector = $vector-&gt;normalize;
</pre> <h3><b>as_list()</b></h3>
<p>Gets the content of a Math::GSL::Vector object as a Perl list.</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new(3);
    ...
    my @values = $vector-&gt;as_list;
</pre> <h3><b>get()</b></h3>
<p>Gets the value of an of a Math::GSL::Vector object.</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new(3);
    ...
    my @values = $vector-&gt;get(2);
</pre>
<p>You can also enter an array of indices to receive their corresponding values:</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new(3);
    ...
    my @values = $vector-&gt;get([0,2]);
</pre> <h3><b>set()</b></h3>
<p>Sets values of an of a Math::GSL::Vector object.</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new(3);
    $vector-&gt;set([1,2], [8,23]);
</pre>
<p>This sets the second and third value to 8 and 23.</p> <h3><b>copy()</b></h3>
<p>Returns a copy of the vector, which has the same length and values but resides at a different location in memory.</p>

<pre>    my $vector = Math::GSL::Vector-&gt;new([10 .. 20]);
    my $copy   = $vector-&gt;copy;
</pre> <h2>DESCRIPTION</h2>
<p>Here is a list of all the functions included in this module :</p>
<dl> 
<dt>gsl_vector_alloc($x)</dt> 
<dd>Create a vector of size $x</dd> 
<dt>gsl_vector_calloc($x)</dt> 
<dd>Create a vector of size $x and initializes all the elements of the vector to zero</dd> 
<dt>&quot;gsl_vector_alloc_from_block&quot;</dt> 
 
<dt>&quot;gsl_vector_alloc_from_vector&quot;</dt> 
 
<dt>gsl_vector_free($v)</dt> 
<dd>Free a previously allocated vector $v</dd> 
<dt>&quot;gsl_vector_view_array($base, $n)&quot;</dt> 
<dd>This function returns a vector view of an array reference $base. The start of the new vector is given by $base and has $n elements. Mathematically, the i-th element of the new vector v' is given by, v'(i) = $base-&gt;[i] where the index i runs from 0 to $n-1. The array containing the elements of v is not owned by the new vector view. When the view goes out of scope the original array will continue to exist. The original memory can only be deallocated by freeing the original pointer base. Of course, the original array should not be deallocated while the view is still in use.</dd> 
<dt>&quot;gsl_vector_const_view_array($base, $n)&quot;</dt> 
<dd>This function is equivalent to gsl_vector_view_array but can be used for arrays which are declared const.</dd> 
<dt>&quot;gsl_vector_view_array_with_stride($base, $stride, $n)&quot;</dt> 
<dd>This function returns a vector view of an array reference $base with an additional $stride argument. The subvector is formed in the same way as for gsl_vector_view_array but the new vector has $n elements with a step-size of $stride from one element to the next in the original array. Mathematically, the i-th element of the new vector v' is given by, v'(i) = $base-&gt;[i*$stride] where the index i runs from 0 to $n-1. Note that the view gives direct access to the underlying elements of the original array. A vector view $view can be passed to any subroutine which takes a vector argument just as a directly allocated vector would be, using $view-&gt;{vector}.</dd> 
<dt>&quot;gsl_vector_const_view_array_with_stride($base, $stride, $n)&quot;</dt> 
<dd>This function is equivalent to gsl_vector_view_array_with_stride but can be used for arrays which are declared const.</dd> 
<dt>&quot;gsl_vector_subvector($v, $offset, $n)&quot;</dt> 
<dd>Return a vector_view type which contains a subvector of $v, with a size of $size, starting from the $offset position</dd> 
<dt>&quot;gsl_vector_subvector_with_stride($v, $offset, $stride, $size)&quot;</dt> 
<dd>Return a vector_view type which contains a subvector of $v, with a size of $size, starting from the $offset position and with a $stride step between each element of $v</dd> 
<dt>&quot;gsl_vector_const_subvector&quot;</dt> 
 
<dt>&quot;gsl_vector_get($v, $i)&quot;</dt> 
<dd>Return the $i-th element of a raw vector $v, where $v is a Math::GSL::Vector object. For example:  <pre>    my $third_element = gsl_vector_get($v-&gt;raw, 3);
    </pre> </dd> 
<dt>&quot;gsl_vector_set($v, $i, $x)&quot;</dt> 
<dd>Return the vector $v with his $i-th element set to $x</dd> 
<dt>&quot;gsl_vector_ptr&quot;</dt> 
 
<dt>&quot;gsl_vector_const_ptr&quot;</dt> 
 
<dt>gsl_vector_set_zero($v)</dt> 
<dd> <pre> set all the elements of $v to 0
    </pre> </dd> 
<dt>&quot;gsl_vector_set_all($v, $x)&quot;</dt> 
<dd>set all the elements of $v to $x</dd> 
<dt>&quot;gsl_vector_set_basis($v, $i)&quot;</dt> 
<dd>set all the elements of $v to 0 except for the $i-th element which is set to 1 and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_fread($file, $v)&quot;</dt> 
<dd>This function reads into the vector $v from the open stream $file opened with gsl_fopen function from the Math::GSL module in binary format. The vector $v must be preallocated with the correct length since the function uses the size of $v to determine how many bytes to read. The return value is 0 for success and 1 if there was a problem reading from the file.</dd> 
<dt>&quot;gsl_vector_fwrite($file, $v)&quot;</dt> 
<dd>This function writes the elements of the vector $v to the stream $file opened with gsl_fopen function from the Math::GSL module in binary format. The return value is 0 for success and 1 if there was a problem writing to the file. Since the data is written in the native binary format it may not be portable between different architectures.</dd> 
<dt>&quot;gsl_vector_fscanf($file, $v)&quot;</dt> 
<dd>This function reads formatted data from the stream $file opened with gsl_fopen function from the Math::GSL module into the vector $v. The vector $v must be preallocated with the correct length since the function uses the size of $v to determine how many numbers to read. The function returns 0 for success and 1 if there was a problem reading from the file.</dd> 
<dt>&quot;gsl_vector_fprintf($file, $v, $format)&quot;</dt> 
<dd>This function writes the elements of the vector $v line-by-line to the stream $file opened with gsl_fopen function from the Math::GSL module using the format specifier $format, which should be one of the &quot;%g&quot;, &quot;%e&quot; or &quot;%f&quot; formats for floating point numbers and &quot;%d&quot; for integers. The function returns 0 for success and 1 if there was a problem writing to the file.</dd> 
<dt>&quot;gsl_vector_memcpy($dest, $src)&quot;</dt> 
<dd>This function copies the elements of the vector $src into the vector $dest and return 0 if the operation succeeded, 1 otherwise. The two vectors must have the same length.</dd> 
<dt>gsl_vector_reverse($v)</dt> 
<dd>reverse the order of the elements of the vector $v and return 0 if the operation succeeded, 1 otherwise</dd> 
<dt>&quot;gsl_vector_swap($v, $v2)&quot;</dt> 
<dd>swap the values of the vectors $v and $v2 and return 0 if the operation succeeded, 1 otherwise</dd> 
<dt>&quot;gsl_vector_swap_elements($v, $i, $j)&quot;</dt> 
<dd>permute the elements at position $i and $j in the vector $v and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>gsl_vector_max($v)</dt> 
<dd> <pre> return the maximum value in the vector $v
    </pre> </dd> 
<dt>gsl_vector_min($v)</dt> 
<dd>return the minimum value in the vector $v</dd> 
<dt>gsl_vector_minmax($v)</dt> 
<dd>return two values, the first is the minimum value in the vector $v and the second is the maximum value.</dd> 
<dt>gsl_vector_max_index($v)</dt> 
<dd>return the position of the maximum value in the vector $v</dd> 
<dt>gsl_vector_min_index($v)</dt> 
<dd>return the position of the minimum value in the vector $v</dd> 
<dt>&quot;gsl_vector_minmax_index&quot;</dt> 
<dd>return two values, the first is the position of the minimum value in the vector $v and the second is the position of the maximum value.</dd> 
<dt>&quot;gsl_vector_add($v, $v2)&quot;</dt> 
<dd>add the elements of $v2 to the elements of $v, the two vectors must have the same length and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_sub($v, $v2)&quot;</dt> 
<dd>subtract the elements of $v2 from the elements of $v, the two vectors must have the same length and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_mul($v, $v2)&quot;</dt> 
<dd>multiply the elements of $v by the elements of $v2, the two vectors must have the same length and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_div($v, $v2)&quot;</dt> 
<dd>divides the elements of $v by the elements of $v2, the two vectors must have the same length and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_scale($v, $x)&quot;</dt> 
<dd>multiplty the elements of the vector $v by a constant $x and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>&quot;gsl_vector_add_constant($v, $x)&quot;</dt> 
<dd>add a constant $x to the elements of the vector $v and return 0 if the operation succeeded, 1 otherwise.</dd> 
<dt>gsl_vector_isnull($v)</dt> 
<dd>verify if all the elements of the vector $v are null, return 0 if it's the case, 1 otherwise.</dd> 
<dt>gsl_vector_ispos($v)</dt> 
<dd>verify if all the elements of the vector $v are positive, return 0 if it's the case, 1 otherwise.</dd> 
<dt>gsl_vector_isneg($v)</dt> 
<dd>verify if all the elements of the vector $v are negative, return 0 if it's the case, 1 otherwise.</dd> 
<dt>gsl_vector_isnonneg($v)</dt> 
<dd>verify if all the elements the vector $v are not negative, return 0 if it's the case, 1 otherwise.</dd>
</dl>
<p>Precision on the vector_view type : every modification you'll make on a vector_view will also modify the original vector. For example, the following code will zero the even elements of the vector $v of length $size, while leaving the odd elements untouched :</p>
<dl> 
<dt>&quot;$v_even= gsl_vector_subvector_with_stride ($v, 0, 2, $size/2);&quot;</dt> 
 
<dt>&quot;gsl_vector_set_zero ($v_even-&gt;{vector});&quot;</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>EXAMPLES</h2>
<p>Here is an example using both interfaces.</p>

<pre>    use Math::GSL::Vector qw/:all/;
    print &quot;We'll create this vector : [0,1,4,9,16] \n&quot;;
    my $vector = Math::GSL::Vector-&gt;new([0,1,4,9,16]);
    my ($min, $max) = gsl_vector_minmax_index($vector-&gt;raw);
    print &quot;We then check the index value of the maximum and minimum values of the vector. \n&quot;;
    print &quot;The index of the maximum should be 4 and we received $max \n&quot;;
    print &quot;The index of the minimum should be 0 and we received $min \n&quot;;
    print &quot;We'll then swap the first and the third elements of the vector \n&quot;;
    gsl_vector_swap_elements($vector-&gt;raw, 0, 3);
    my @got = $vector-&gt;as_list;
    print &quot;The vector should now be like this : [9,1,4,0,16] \n&quot;;
    print &quot;and we received : [ @got ]\n&quot;;
</pre> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
