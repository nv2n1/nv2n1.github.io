---
title: "Algorithm::Combinatorics(3)"
name: "algorithm-combinatorics"
section: "3"
letter: "a"
url: "/docs/linux/man/3-algorithm-combinatorics/"
description: "Algorithm::Combinatorics – Efficient generation of combinatorial sequences"
---

<p>Algorithm::Combinatorics – Efficient generation of combinatorial sequences</p> <h2>SYNOPSIS</h2>
<pre><code> use Algorithm::Combinatorics qw(permutations);
 my @data = qw(a b c);
 # scalar context gives an iterator
 my $iter = permutations(\@data);
 while (my $p = $iter-&gt;next) {
     # ...
 }
 # list context slurps
 my @all_permutations = permutations(\@data);</code></pre><h2>VERSION</h2>
<p>This documentation refers to Algorithm::Combinatorics version 0.26.</p> <h2>DESCRIPTION</h2>
<p>Algorithm::Combinatorics is an efficient generator of combinatorial sequences. Algorithms are selected from the literature (work in progress, see &quot;REFERENCES&quot;). Iterators do not use recursion, nor stacks, and are written in C.</p>
<p>Tuples are generated in lexicographic order, except in subsets().</p> <h2>SUBROUTINES</h2>
<p>Algorithm::Combinatorics provides these subroutines:</p>

<pre>    permutations(\@data)
    circular_permutations(\@data)
    derangements(\@data)
    complete_permutations(\@data)
    variations(\@data, $k)
    variations_with_repetition(\@data, $k)
    tuples(\@data, $k)
    tuples_with_repetition(\@data, $k)
    combinations(\@data, $k)
    combinations_with_repetition(\@data, $k)
    partitions(\@data[, $k])
    subsets(\@data[, $k])
</pre>
<p>All of them are context-sensitive:</p>
<ul> <li>In scalar context subroutines return an iterator that responds to the next() method. Using this object you can iterate over the sequence of tuples one by one this way:  <pre>    my $iter = combinations(\@data, $k);
    while (my $c = $iter-&gt;next) {
        # ...
    }
    </pre> <p>The next() method returns an arrayref to the next tuple, if any, or &quot;undef&quot; if the sequence is exhausted.</p> <p>Memory usage is minimal, no recursion and no stacks are involved.</p> </li> <li>In list context subroutines slurp the entire set of tuples. This behaviour is offered for convenience, but take into account that the resulting array may be really huge:  <pre>    my @all_combinations = combinations(\@data, $k);
    </pre> </li>
</ul> <h3>permutations(\@data)</h3>
<p>The permutations of @data are all its reorderings. For example, the permutations of &quot;@data = (1, 2, 3)&quot; are:</p>

<pre>    (1, 2, 3)
    (1, 3, 2)
    (2, 1, 3)
    (2, 3, 1)
    (3, 1, 2)
    (3, 2, 1)
</pre>
<p>The number of permutations of &quot;n&quot; elements is:</p>

<pre>    n! = 1,                  if n = 0
    n! = n*(n-1)*...*1,      if n &gt; 0
</pre>
<p>See some values at &lt;http://www.research.att.com/~njas/sequences/A000142&gt;.</p> <h3>circular_permutations(\@data)</h3>
<p>The circular permutations of @data are its arrangements around a circle, where only relative order of elements matter, rather than their actual position. Think possible arrangements of people around a circular table for dinner according to whom they have to their right and left, no matter the actual chair they sit on.</p>
<p>For example the circular permutations of &quot;@data = (1, 2, 3, 4)&quot; are:</p>

<pre>    (1, 2, 3, 4)
    (1, 2, 4, 3)
    (1, 3, 2, 4)
    (1, 3, 4, 2)
    (1, 4, 2, 3)
    (1, 4, 3, 2)
</pre>
<p>The number of circular permutations of &quot;n&quot; elements is:</p>

<pre>        n! = 1,                      if 0 &lt;= n &lt;= 1
    (n-1)! = (n-1)*(n-2)*...*1,      if n &gt; 1
</pre>
<p>See a few numbers in a comment of &lt;http://www.research.att.com/~njas/sequences/A000142&gt;.</p> <h3>derangements(\@data)</h3>
<p>The derangements of @data are those reorderings that have no element in its original place. In jargon those are the permutations of @data with no fixed points. For example, the derangements of &quot;@data = (1, 2, 3)&quot; are:</p>

<pre>    (2, 3, 1)
    (3, 1, 2)
</pre>
<p>The number of derangements of &quot;n&quot; elements is:</p>

<pre>    d(n) = 1,                       if n = 0
    d(n) = n*d(n-1) + (-1)**n,      if n &gt; 0
</pre>
<p>See some values at &lt;http://www.research.att.com/~njas/sequences/A000166&gt;.</p> <h3>complete_permutations(\@data)</h3>
<p>This is an alias for &quot;derangements&quot;, documented above.</p> <h3>variations(\@data, $k)</h3>
<p>The variations of length $k of @data are all the tuples of length $k consisting of elements of @data. For example, for &quot;@data = (1, 2, 3)&quot; and &quot;$k = 2&quot;:</p>

<pre>    (1, 2)
    (1, 3)
    (2, 1)
    (2, 3)
    (3, 1)
    (3, 2)
</pre>
<p>For this to make sense, $k has to be less than or equal to the length of @data.</p>
<p>Note that</p>

<pre>    permutations(\@data);
</pre>
<p>is equivalent to</p>

<pre>    variations(\@data, scalar @data);
</pre>
<p>The number of variations of &quot;n&quot; elements taken in groups of &quot;k&quot; is:</p>

<pre>    v(n, k) = 1,                        if k = 0
    v(n, k) = n*(n-1)*...*(n-k+1),      if 0 &lt; k &lt;= n
</pre> <h3>variations_with_repetition(\@data, $k)</h3>
<p>The variations with repetition of length $k of @data are all the tuples of length $k consisting of elements of @data, including repetitions. For example, for &quot;@data = (1, 2, 3)&quot; and &quot;$k = 2&quot;:</p>

<pre>    (1, 1)
    (1, 2)
    (1, 3)
    (2, 1)
    (2, 2)
    (2, 3)
    (3, 1)
    (3, 2)
    (3, 3)
</pre>
<p>Note that $k can be greater than the length of @data. For example, for &quot;@data = (1, 2)&quot; and &quot;$k = 3&quot;:</p>

<pre>    (1, 1, 1)
    (1, 1, 2)
    (1, 2, 1)
    (1, 2, 2)
    (2, 1, 1)
    (2, 1, 2)
    (2, 2, 1)
    (2, 2, 2)
</pre>
<p>The number of variations with repetition of &quot;n&quot; elements taken in groups of &quot;k &gt;= 0&quot; is:</p>

<pre>    vr(n, k) = n**k
</pre> <h3>tuples(\@data, $k)</h3>
<p>This is an alias for &quot;variations&quot;, documented above.</p> <h3>tuples_with_repetition(\@data, $k)</h3>
<p>This is an alias for &quot;variations_with_repetition&quot;, documented above.</p> <h3>combinations(\@data, $k)</h3>
<p>The combinations of length $k of @data are all the sets of size $k consisting of elements of @data. For example, for &quot;@data = (1, 2, 3, 4)&quot; and &quot;$k = 3&quot;:</p>

<pre>    (1, 2, 3)
    (1, 2, 4)
    (1, 3, 4)
    (2, 3, 4)
</pre>
<p>For this to make sense, $k has to be less than or equal to the length of @data.</p>
<p>The number of combinations of &quot;n&quot; elements taken in groups of &quot;0 &lt;= k &lt;= n&quot; is:</p>

<pre>    n choose k = n!/(k!*(n-k)!)
</pre> <h3>combinations_with_repetition(\@data, $k);</h3>
<p>The combinations of length $k of an array @data are all the bags of size $k consisting of elements of @data, with repetitions. For example, for &quot;@data = (1, 2, 3)&quot; and &quot;$k = 2&quot;:</p>

<pre>    (1, 1)
    (1, 2)
    (1, 3)
    (2, 2)
    (2, 3)
    (3, 3)
</pre>
<p>Note that $k can be greater than the length of @data. For example, for &quot;@data = (1, 2, 3)&quot; and &quot;$k = 4&quot;:</p>

<pre>    (1, 1, 1, 1)
    (1, 1, 1, 2)
    (1, 1, 1, 3)
    (1, 1, 2, 2)
    (1, 1, 2, 3)
    (1, 1, 3, 3)
    (1, 2, 2, 2)
    (1, 2, 2, 3)
    (1, 2, 3, 3)
    (1, 3, 3, 3)
    (2, 2, 2, 2)
    (2, 2, 2, 3)
    (2, 2, 3, 3)
    (2, 3, 3, 3)
    (3, 3, 3, 3)
</pre>
<p>The number of combinations with repetition of &quot;n&quot; elements taken in groups of &quot;k &gt;= 0&quot; is:</p>

<pre>    n+k-1 over k = (n+k-1)!/(k!*(n-1)!)
</pre> <h3>partitions(\@data[, $k])</h3>
<p>A partition of @data is a division of @data in separate pieces. Technically that's a set of subsets of @data which are non-empty, disjoint, and whose union is @data. For example, the partitions of &quot;@data = (1, 2, 3)&quot; are:</p>

<pre>    ((1, 2, 3))
    ((1, 2), (3))
    ((1, 3), (2))
    ((1), (2, 3))
    ((1), (2), (3))
</pre>
<p>This subroutine returns in consequence tuples of tuples. The top-level tuple (an arrayref) represents the partition itself, whose elements are tuples (arrayrefs) in turn, each one representing a subset of @data.</p>
<p>The number of partitions of a set of &quot;n&quot; elements are known as Bell numbers, and satisfy the recursion:</p>

<pre>    B(0) = 1
    B(n+1) = (n over 0)B(0) + (n over 1)B(1) + ... + (n over n)B(n)
</pre>
<p>See some values at &lt;http://www.research.att.com/~njas/sequences/A000110&gt;.</p>
<p>If you pass the optional parameter $k, the subroutine generates only partitions of size $k. This uses an specific algorithm for partitions of known size, which is more efficient than generating all partitions and filtering them by size.</p>
<p>Note that in that case the subsets themselves may have several sizes, it is the number of elements <i>of the partition</i> which is $k. For instance if @data has 5 elements there are partitions of size 2 that consist of a subset of size 2 and its complement of size 3; and partitions of size 2 that consist of a subset of size 1 and its complement of size 4. In both cases the partitions have the same size, they have two elements.</p>
<p>The number of partitions of size &quot;k&quot; of a set of &quot;n&quot; elements are known as Stirling numbers of the second kind, and satisfy the recursion:</p>

<pre>    S(0, 0) = 1
    S(n, 0) = 0 if n &gt; 0
    S(n, 1) = S(n, n) = 1
    S(n, k) = S(n-1, k-1) + kS(n-1, k)
</pre> <h3>subsets(\@data[, $k])</h3>
<p>This subroutine iterates over the subsets of data, which is assumed to represent a set. If you pass the optional parameter $k the iteration runs over subsets of data of size $k.</p>
<p>The number of subsets of a set of &quot;n&quot; elements is</p>

<pre>  2**n
</pre>
<p>See some values at &lt;http://www.research.att.com/~njas/sequences/A000079&gt;.</p> <h2>CORNER CASES</h2>
<p>Since version 0.05 subroutines are more forgiving for unsual values of $k:</p>
<ul> <li>If $k is less than zero no tuple exists. Thus, the very first call to the iterator's next() method returns &quot;undef&quot;, and a call in list context returns the empty list. (See &quot;DIAGNOSTICS&quot;.)</li> <li>If $k is zero we have one tuple, the empty tuple. This is a different case than the former: when $k is negative there are no tuples at all, when $k is zero there is one tuple. The rationale for this behaviour is the same rationale for n choose 0 = 1: the empty tuple is a subset of @data with &quot;$k = 0&quot; elements, so it complies with the definition.</li> <li>If $k is greater than the size of @data, and we are calling a subroutine that does not generate tuples with repetitions, no tuple exists. Thus, the very first call to the iterator's next() method returns &quot;undef&quot;, and a call in list context returns the empty list. (See &quot;DIAGNOSTICS&quot;.)</li>
</ul>
<p>In addition, since 0.05 empty @datas are supported as well.</p> <h2>EXPORT</h2>
<p>Algorithm::Combinatorics exports nothing by default. Each of the subroutines can be exported on demand, as in</p>

<pre>    use Algorithm::Combinatorics qw(combinations);
</pre>
<p>and the tag &quot;all&quot; exports them all:</p>

<pre>    use Algorithm::Combinatorics qw(:all);
</pre> <h2>DIAGNOSTICS</h2> <h3>Warnings</h3>
<p>The following warnings may be issued:</p>
<dl> 
<dt>Useless use of %s in void context</dt> 
<dd>A subroutine was called in void context.</dd> 
<dt>Parameter k is negative</dt> 
<dd>A subroutine was called with a negative k.</dd> 
<dt>Parameter k is greater than the size of data</dt> 
<dd>A subroutine that does not generate tuples with repetitions was called with a k greater than the size of data.</dd>
</dl> <h3>Errors</h3>
<p>The following errors may be thrown:</p>
<dl> 
<dt>Missing parameter data</dt> 
<dd>A subroutine was called with no parameters.</dd> 
<dt>Missing parameter k</dt> 
<dd>A subroutine that requires a second parameter k was called without one.</dd> 
<dt>Parameter data is not an arrayref</dt> 
<dd>The first parameter is not an arrayref (tested with &quot;<b>reftype()</b>&quot; from Scalar::Util.)</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Algorithm::Combinatorics is known to run under perl 5.6.2. The distribution uses Test::More and FindBin for testing, Scalar::Util for reftype(), and XSLoader for XS.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-algorithm-combinatorics@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Algorithm-Combinatorics&gt;.</p> <h2>SEE ALSO</h2>
<p>Math::Combinatorics is a pure Perl module that offers similar features.</p>
<p>List::PowerSet offers a fast pure-Perl generator of power sets that Algorithm::Combinatorics copies and translates to XS.</p> <h2>BENCHMARKS</h2>
<p>There are some benchmarks in the <i>benchmarks</i> directory of the distribution.</p> <h2>REFERENCES</h2>
<p>[1] Donald E. Knuth, <i>The Art of Computer Programming, Volume 4, Fascicle 2: Generating All Tuples and Permutations</i>. Addison Wesley Professional, 2005. ISBN 0201853930.</p>
<p>[2] Donald E. Knuth, <i>The Art of Computer Programming, Volume 4, Fascicle 3: Generating All Combinations and Partitions</i>. Addison Wesley Professional, 2005. ISBN 0201853949.</p>
<p>[3] Michael Orlov, <i>Efficient Generation of Set Partitions</i>, &lt;http://www.informatik.uni-ulm.de/ni/Lehre/WS03/DMM/Software/partitions.pdf&gt;.</p> <h2>AUTHOR</h2>
<p>Xavier Noria (FXN), &lt;fxn@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2012 Xavier Noria, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
