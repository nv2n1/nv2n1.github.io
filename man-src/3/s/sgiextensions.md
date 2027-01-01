---

title: "sgiextensions(3)"
name: "sgiextensions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sgiextensions/"
description: "SGIextensions – SGI"
---

<p>SGIextensions – SGI</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class __gnu_cxx::binary_compose&lt; _Operation1, _Operation2, _Operation3 &gt; An SGI extension . struct __gnu_cxx::constant_binary_fun&lt; _Result, _Arg1, _Arg2 &gt; An SGI extension . struct __gnu_cxx::constant_unary_fun&lt; _Result, _Argument &gt; An SGI extension . struct __gnu_cxx::constant_void_fun&lt; _Result &gt; An SGI extension . class __gnu_cxx::hash_map&lt; _Key, _Tp, _HashFn, _EqualKey, _Alloc &gt; class __gnu_cxx::hash_multimap&lt; _Key, _Tp, _HashFn, _EqualKey, _Alloc &gt; class __gnu_cxx::hash_multiset&lt; _Value, _HashFcn, _EqualKey, _Alloc &gt; class __gnu_cxx::hash_set&lt; _Value, _HashFcn, _EqualKey, _Alloc &gt; struct __gnu_cxx::project1st&lt; _Arg1, _Arg2 &gt; An SGI extension . struct __gnu_cxx::project2nd&lt; _Arg1, _Arg2 &gt; An SGI extension . struct __gnu_cxx::rb_tree&lt; _Key, _Value, _KeyOfValue, _Compare, _Alloc &gt; class __gnu_cxx::rope&lt; _CharT, _Alloc &gt; struct __gnu_cxx::select1st&lt; _Pair &gt; An SGI extension . struct __gnu_cxx::select2nd&lt; _Pair &gt; An SGI extension . class __gnu_cxx::slist&lt; _Tp, _Alloc &gt; class __gnu_cxx::subtractive_rng struct __gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt; class __gnu_cxx::unary_compose&lt; _Operation1, _Operation2 &gt; An SGI extension .</p><h3>Functions</h3><p>template&lt;typename _Tp&gt; const _Tp &amp; __gnu_cxx::__median (const _Tp &amp;__a, const _Tp &amp;__b, const _Tp &amp;__c) Find the median of three values. template&lt;typename _Tp, typename _Compare&gt; const _Tp &amp; __gnu_cxx::__median (const _Tp &amp;__a, const _Tp &amp;__b, const _Tp &amp;__c, _Compare __comp) Find the median of three values using a predicate for comparison. size_t std::bitset&lt; _Nb &gt;::_Find_first () const noexcept Finds the index of the first on"bit. size_t std::bitset&lt; _Nb &gt;::_Find_next (size_t __prev) const noexcept Finds the index of the next on"bitafterprev. template&lt;class _Operation1, class _Operation2&gt; unary_compose&lt; _Operation1, _Operation2 &gt; __gnu_cxx::compose1 (const _Operation1 &amp;__fn1, const _Operation2 &amp;__fn2) An SGI extension . template&lt;class _Operation1, class _Operation2, class _Operation3&gt; binary_compose&lt; _Operation1, _Operation2, _Operation3 &gt; __gnu_cxx::compose2 (const _Operation1 &amp;__fn1, const _Operation2 &amp;__fn2, const _Operation3 &amp;__fn3) An SGI extension . template&lt;class _Result&gt; constant_void_fun&lt; _Result &gt; __gnu_cxx::constant0 (const _Result &amp;__val) An SGI extension . template&lt;class _Result&gt; constant_unary_fun&lt; _Result, _Result &gt; __gnu_cxx::constant1 (const _Result &amp;__val) An SGI extension . template&lt;class _Result&gt; constant_binary_fun&lt; _Result, _Result, _Result &gt; __gnu_cxx::constant2 (const _Result &amp;__val) An SGI extension . template&lt;typename _InputIterator, typename _Size, typename _OutputIterator&gt; std::pair&lt; _InputIterator, _OutputIterator &gt; __gnu_cxx::copy_n (_InputIterator __first, _Size __count, _OutputIterator __result) Copies the range [first,first+count) into [result,result+count). template&lt;typename _InputIterator, typename _Distance&gt; void __gnu_cxx::distance (_InputIterator __first, _InputIterator __last, _Distance &amp;__n) template&lt;class _Tp&gt; _Tp __gnu_cxx::identity_element (std::multiplies&lt; _Tp &gt;) An SGI extension . template&lt;class _Tp&gt; _Tp __gnu_cxx::identity_element (std::plus&lt; _Tp &gt;) An SGI extension . template&lt;typename _InputIterator1, typename _InputIterator2&gt; int __gnu_cxx::lexicographical_compare_3way (_InputIterator1 __first1, _InputIterator1 __last1, _InputIterator2 __first2, _InputIterator2 __last2) memcmp on steroids. template&lt;typename _Tp, typename _Integer&gt; _Tp __gnu_cxx::power (_Tp __x, _Integer __n) template&lt;typename _Tp, typename _Integer, typename _MonoidOperation&gt; _Tp __gnu_cxx::power (_Tp __x, _Integer __n, _MonoidOperation __monoid_op) template&lt;typename _InputIterator, typename _RandomAccessIterator&gt; _RandomAccessIterator __gnu_cxx::random_sample (_InputIterator __first, _InputIterator __last, _RandomAccessIterator __out_first, _RandomAccessIterator __out_last) template&lt;typename _InputIterator, typename _RandomAccessIterator, typename _RandomNumberGenerator&gt; _RandomAccessIterator __gnu_cxx::random_sample (_InputIterator __first, _InputIterator __last, _RandomAccessIterator __out_first, _RandomAccessIterator __out_last, _RandomNumberGenerator &amp;__rand) template&lt;typename _ForwardIterator, typename _OutputIterator, typename _Distance&gt; _OutputIterator __gnu_cxx::random_sample_n (_ForwardIterator __first, _ForwardIterator __last, _OutputIterator __out, const _Distance __n) template&lt;typename _ForwardIterator, typename _OutputIterator, typename _Distance, typename _RandomNumberGenerator&gt; _OutputIterator __gnu_cxx::random_sample_n (_ForwardIterator __first, _ForwardIterator __last, _OutputIterator __out, const _Distance __n, _RandomNumberGenerator &amp;__rand) template&lt;typename _InputIter, typename _Size, typename _ForwardIter&gt; std::pair&lt; _InputIter, _ForwardIter &gt; __gnu_cxx::uninitialized_copy_n (_InputIter __first, _Size __count, _ForwardIter __result) Copies the range [first,last) into result. bitset&lt; _Nb &gt; &amp; std::bitset&lt; _Nb &gt;::_Unchecked_set (size_t __pos) noexcept bitset&lt; _Nb &gt; &amp; std::bitset&lt; _Nb &gt;::_Unchecked_set (size_t __pos, int __val) noexcept bitset&lt; _Nb &gt; &amp; std::bitset&lt; _Nb &gt;::_Unchecked_reset (size_t __pos) noexcept bitset&lt; _Nb &gt; &amp; std::bitset&lt; _Nb &gt;::_Unchecked_flip (size_t __pos) noexcept constexpr bool std::bitset&lt; _Nb &gt;::_Unchecked_test (size_t __pos) const noexcept</p><h2>Detailed Description</h2>
<p>Because libstdc++ based its implementation of the STL subsections of the library on the SGI 3.3 implementation, we inherited their extensions as well.</p>

<p>They are additionally documented in the online documentation, a copy of which is also shipped with the library source code (in .../docs/html/documentation.html). You can also read the documentation on SGI's site, which is still running even though the code is not maintained.</p>

<p><b>NB</b> that the following notes are pulled from various comments all over the place, so they may seem stilted.</p>
<p>The identity_element functions are not part of the C++ standard; SGI provided them as an extension. Its argument is an operation, and its return value is the identity element for that operation. It is overloaded for addition and multiplication, and you can overload it for your own nefarious operations.</p>

<p>As an extension to the binders, SGI provided composition functors and wrapper functions to aid in their creation. The unary_compose functor is constructed from two functions/functors, f and g. Calling operator() with a single argument x returns f(g(x)). The function compose1 takes the two functions and constructs a unary_compose variable for you.</p>

<p>binary_compose is constructed from three functors, f, g1, and g2. Its operator() returns f(g1(x),g2(x)). The function compose2 takes f, g1, and g2, and constructs the binary_compose instance for you. For example, if f returns an int, then</p>

<pre>int answer = (compose2(f,g1,g2))(x);
</pre>
<p> <br/> is equivalent to</p>

<pre>int temp1 = g1(x);
int temp2 = g2(x);
int answer = f(temp1,temp2);
</pre>
<p> <br/> But the first form is more compact, and can be passed around as a functor to other algorithms.</p>

<p>As an extension, SGI provided a functor called identity. When a functor is required but no operations are desired, this can be used as a pass-through. Its operator() returns its argument unchanged.</p>

<p>select1st and select2nd are extensions provided by SGI. Their operator()s take a std::pair as an argument, and return either the first member or the second member, respectively. They can be used (especially with the composition functors) to <i>strip</i> data from a sequence before performing the remainder of an algorithm.</p>

<p>The operator() of the project1st functor takes two arbitrary arguments and returns the first one, while project2nd returns the second one. They are extensions provided by SGI.</p>

<p>These three functors are each constructed from a single arbitrary variable/value. Later, their operator()s completely ignore any arguments passed, and return the stored value.</p>
<ul> <li>constant_void_fun's operator() takes no arguments</li> <li>constant_unary_fun's operator() takes one argument (ignored)</li> <li>constant_binary_fun's operator() takes two arguments (ignored)</li>
</ul>
<p>The helper creator functions constant0, constant1, and constant2 each take a <i>result</i> argument and construct variables of the appropriate functor type.</p> <h2>Function Documentation</h2> <h3>template&lt;typename _Tp&gt; const _Tp &amp; __gnu_cxx::__median (const _Tp &amp; __a, const _Tp &amp; __b, const _Tp &amp; __c)</h3>
<p>Find the median of three values.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> A value.
<br/>
<i>__b</i> A value.
<br/>
<i>__c</i> A value.</p>
<p><b>Returns</b></p>
<p>One of a, b or c.</p>
<p>If {l,m,n} is some convolution of {a,b,c} such that l&lt;=m&lt;=n then the value returned will be m. This is an SGI extension.</p> <h3>template&lt;typename _Tp, typename _Compare&gt; const _Tp &amp; __gnu_cxx::__median (const _Tp &amp; __a, const _Tp &amp; __b, const _Tp &amp; __c, _Compare __comp)</h3>
<p>Find the median of three values using a predicate for comparison.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> A value.
<br/>
<i>__b</i> A value.
<br/>
<i>__c</i> A value.
<br/>
<i>__comp</i> A binary predicate.</p>
<p><b>Returns</b></p>
<p>One of a, b or c.</p>
<p>If {l,m,n} is some convolution of {a,b,c} such that comp(l,m) and comp(m,n) are both true then the value returned will be m. This is an SGI extension.</p> <h3>template&lt;size_t _Nb&gt; size_t <b>std::bitset</b>&lt; _Nb &gt;::_Find_first () const [inline], [noexcept]</h3>
<p>Finds the index of the first &quot;on&quot; bit.</p>
<p><b>Returns</b></p>
<p>The index of the first bit set, or size() if not found.</p>
<p><b>See also</b></p>
<p>_Find_next</p> <h3>template&lt;size_t _Nb&gt; size_t <b>std::bitset</b>&lt; _Nb &gt;::_Find_next (size_t __prev) const [inline], [noexcept]</h3>
<p>Finds the index of the next &quot;on&quot; bit after prev.</p>
<p><b>Returns</b></p>
<p>The index of the next bit set, or size() if not found.</p>
<p><b>Parameters</b></p>
<p><i>__prev</i> Where to start searching.</p>
<p><b>See also</b></p>
<p>_Find_first</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::_Unchecked_flip (size_t __pos) [inline], [noexcept]</h3>
<p>These versions of single-bit set, reset, flip, and test are extensions from the SGI version. They do no range checking.</p>
<p>Referenced by <b>flip()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::_Unchecked_reset (size_t __pos) [inline], [noexcept]</h3>
<p>These versions of single-bit set, reset, flip, and test are extensions from the SGI version. They do no range checking.</p>
<p>Referenced by <b>reset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::_Unchecked_set (size_t __pos) [inline], [noexcept]</h3>
<p>These versions of single-bit set, reset, flip, and test are extensions from the SGI version. They do no range checking.</p>
<p>Referenced by <b>set()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::_Unchecked_set (size_t __pos, int __val) [inline], [noexcept]</h3>
<p>These versions of single-bit set, reset, flip, and test are extensions from the SGI version. They do no range checking.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::_Unchecked_test (size_t __pos) const [inline], [constexpr], [noexcept]</h3>
<p>These versions of single-bit set, reset, flip, and test are extensions from the SGI version. They do no range checking.</p>
<p>Referenced by <b>operator[]()</b>, and <b>test()</b>.</p> <h3>template&lt;class _Operation1, class _Operation2&gt; <b>unary_compose</b>&lt; _Operation1, _Operation2 &gt; __gnu_cxx::compose1 (const _Operation1 &amp; __fn1, const _Operation2 &amp; __fn2) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;class _Operation1, class _Operation2, class _Operation3&gt; <b>binary_compose</b>&lt; _Operation1, _Operation2, _Operation3 &gt; __gnu_cxx::compose2 (const _Operation1 &amp; __fn1, const _Operation2 &amp; __fn2, const _Operation3 &amp; __fn3) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;class _Result&gt; <b>constant_void_fun</b>&lt; _Result &gt; __gnu_cxx::constant0 (const _Result &amp; __val) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;class _Result&gt; <b>constant_unary_fun</b>&lt; _Result, _Result &gt; __gnu_cxx::constant1 (const _Result &amp; __val) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;class _Result&gt; <b>constant_binary_fun</b>&lt; _Result, _Result, _Result &gt; __gnu_cxx::constant2 (const _Result &amp; __val) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;typename _InputIterator, typename _Size, typename _OutputIterator&gt; <b>std::pair</b>&lt; _InputIterator, _OutputIterator &gt; __gnu_cxx::copy_n (_InputIterator __first, _Size __count, _OutputIterator __result) [inline]</h3>
<p>Copies the range [first,first+count) into [result,result+count).</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__count</i> The number of elements to copy.
<br/>
<i>__result</i> An output iterator.</p>
<p><b>Returns</b></p>
<p>A std::pair composed of first+count and result+count.</p>
<p>This is an SGI extension. This inline function will boil down to a call to memmove whenever possible. Failing that, if random access iterators are passed, then the loop count will be known (and therefore a candidate for compiler optimizations such as unrolling).</p>
<p>References <b>std::__iterator_category()</b>.</p> <h3>template&lt;typename _InputIterator, typename _Distance&gt; void __gnu_cxx::distance (_InputIterator __first, _InputIterator __last, _Distance &amp; __n) [inline]</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>
<p>References <b>std::__iterator_category()</b>, and <b>distance()</b>.</p>
<p>Referenced by <b>__gnu_cxx::temporary_buffer&lt; _ForwardIterator, _Tp &gt;::temporary_buffer()</b>, and <b>distance()</b>.</p> <h3>template&lt;class _Tp&gt; _Tp __gnu_cxx::identity_element (<b>std::multiplies</b>&lt; _Tp &gt; ) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;class _Tp&gt; _Tp __gnu_cxx::identity_element (<b>std::plus</b>&lt; _Tp &gt; ) [inline]</h3>
<p>An <b>SGI extension </b>.</p> <h3>template&lt;typename _InputIterator1, typename _InputIterator2&gt; int __gnu_cxx::lexicographical_compare_3way (_InputIterator1 __first1, _InputIterator1 __last1, _InputIterator2 __first2, _InputIterator2 __last2)</h3>
<p>memcmp on steroids.</p>
<p><b>Parameters</b></p>
<p><i>__first1</i> An input iterator.
<br/>
<i>__last1</i> An input iterator.
<br/>
<i>__first2</i> An input iterator.
<br/>
<i>__last2</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>An int, as with memcmp.</p>
<p>The return value will be less than zero if the first range is <i>lexigraphically less than</i> the second, greater than zero if the second range is <i>lexigraphically less than</i> the first, and zero otherwise. This is an SGI extension.</p> <h3>template&lt;typename _Tp, typename _Integer&gt; _Tp __gnu_cxx::power (_Tp __x, _Integer __n) [inline]</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p> <h3>template&lt;typename _Tp, typename _Integer, typename _MonoidOperation&gt; _Tp __gnu_cxx::power (_Tp __x, _Integer __n, _MonoidOperation __monoid_op) [inline]</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p> <h3>template&lt;typename _InputIterator, typename _RandomAccessIterator&gt; _RandomAccessIterator __gnu_cxx::random_sample (_InputIterator __first, _InputIterator __last, _RandomAccessIterator __out_first, _RandomAccessIterator __out_last) [inline]</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p> <h3>template&lt;typename _InputIterator, typename _RandomAccessIterator, typename _RandomNumberGenerator&gt; _RandomAccessIterator __gnu_cxx::random_sample (_InputIterator __first, _InputIterator __last, _RandomAccessIterator __out_first, _RandomAccessIterator __out_last, _RandomNumberGenerator &amp; __rand) [inline]</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p> <h3>template&lt;typename _ForwardIterator, typename _OutputIterator, typename _Distance&gt; _OutputIterator __gnu_cxx::random_sample_n (_ForwardIterator __first, _ForwardIterator __last, _OutputIterator __out, const _Distance __n)</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>
<p>References <b>std::distance()</b>, <b>std::min()</b>, and <b>random_sample_n()</b>.</p>
<p>Referenced by <b>random_sample_n()</b>.</p> <h3>template&lt;typename _ForwardIterator, typename _OutputIterator, typename _Distance, typename _RandomNumberGenerator&gt; _OutputIterator __gnu_cxx::random_sample_n (_ForwardIterator __first, _ForwardIterator __last, _OutputIterator __out, const _Distance __n, _RandomNumberGenerator &amp; __rand)</h3>
<p>This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>
<p>References <b>std::distance()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _InputIter, typename _Size, typename _ForwardIter&gt; <b>std::pair</b>&lt; _InputIter, _ForwardIter &gt; __gnu_cxx::uninitialized_copy_n (_InputIter __first, _Size __count, _ForwardIter __result) [inline]</h3>
<p>Copies the range [first,last) into result.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__count</i> Length
<br/>
<i>__result</i> An output iterator.</p>
<p><b>Returns</b></p>
<p>__result + (__first + __count)</p>
<p>Like copy(), but does not require an initialized output range.</p>
<p>References <b>std::__iterator_category()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
