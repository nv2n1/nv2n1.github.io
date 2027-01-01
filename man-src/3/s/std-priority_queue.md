---
title: "std::priority_queue(3)"
name: "std-priority_queue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-priority_queue/"
description: "std::priority_queue< _Tp, _Sequence, _Compare > – A standard container automatically sorting its contents."
---

<p>std::priority_queue&lt; _Tp, _Sequence, _Compare &gt; – A standard container automatically sorting its contents.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_queue.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Sequence::const_reference const_reference
typedef _Sequence container_type
typedef _Sequence::reference reference
typedef _Sequence::size_type size_type
typedef _Compare value_compare
typedef _Sequence::value_type value_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Seq = _Sequence, typename _Requires = typename enable_if&lt;__and_&lt;is_default_constructible&lt;_Compare&gt;, is_default_constructible&lt;_Seq&gt;&gt;::value&gt;::type&gt; priority_queue () Default constructor creates no elements. template&lt;typename _InputIterator&gt; priority_queue (_InputIterator __first, _InputIterator __last, const _Compare &amp;__x, const _Sequence &amp;__s) Builds a queue from a range. template&lt;typename _InputIterator&gt; priority_queue (_InputIterator __first, _InputIterator __last, const _Compare &amp;__x=_Compare(), _Sequence &amp;&amp;__s=_Sequence()) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (const _Alloc &amp;__a) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (const _Compare &amp;__x, _Sequence &amp;&amp;__c, const _Alloc &amp;__a) priority_queue (const _Compare &amp;__x, _Sequence &amp;&amp;__s=_Sequence()) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (const _Compare &amp;__x, const _Alloc &amp;__a) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (const _Compare &amp;__x, const _Sequence &amp;__c, const _Alloc &amp;__a) priority_queue (const _Compare &amp;__x, const _Sequence &amp;__s) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (const priority_queue &amp;__q, const _Alloc &amp;__a) template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; priority_queue (priority_queue &amp;&amp;__q, const _Alloc &amp;__a) template&lt;typename... _Args&gt; void emplace (_Args &amp;&amp;... __args) bool empty () const void pop () Removes first element. void push (const value_type &amp;__x) Add data to the queue. void push (value_type &amp;&amp;__x) size_type size () const void swap (priority_queue &amp;__pq) noexcept(__and_&lt;//c++1z or gnu++11 __is_nothrow_swappable&lt; _Sequence &gt;, __is_nothrow_swappable&lt; _Compare &gt; &gt;::value) const_reference top () const</p><h3>Protected Attributes</h3><p>_Sequence c _Compare comp</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt;</h3>
<p>class std::priority_queue&lt; _Tp, _Sequence, _Compare &gt;&quot;A standard container automatically sorting its contents.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Sequence</i> Type of underlying sequence, defaults to vector&lt;_Tp&gt;.
<br/>
<i>_Compare</i> Comparison function object type, defaults to less&lt;_Sequence::value_type&gt;.</p>
<p>This is not a true container, but an <i>adaptor</i>. It holds another container, and provides a wrapper interface to that container. The wrapper is what enforces priority-based sorting and queue behavior. Very few of the standard container/sequence interface requirements are met (e.g., iterators).</p>

<p>The second template parameter defines the type of the underlying sequence/container. It defaults to std::vector, but it can be any type that supports front(), push_back, pop_back, and random-access iterators, such as std::deque or an appropriate user-defined type.</p>

<p>The third template parameter supplies the means of making priority comparisons. It defaults to less&lt;value_type&gt; but can be anything defining a strict weak ordering.</p>

<p>Members not found in <i>normal</i> containers are container_type, which is a typedef for the second Sequence parameter, and push, pop, and top, which are standard queue operations.</p>

<p><b>Note</b></p>
<p>No equality/comparison operators are provided for priority_queue.</p>
<p>Sorting of the elements takes place as they are added to, and removed from, the priority_queue using the priority_queue's member functions. If you access the elements by other means, and change their data such that the sorting order would be different, the priority_queue will not re-sort the elements for you. (How could it know to do so?)</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; template&lt;typename _Seq = _Sequence, typename _Requires = typename enable_if&lt;__and_&lt;is_default_constructible&lt;_Compare&gt;,				is_default_constructible&lt;_Seq&gt;&gt;::value&gt;::type&gt; <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::priority_queue () [inline]</h3>
<p>Default constructor creates no elements.</p> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::priority_queue (_InputIterator __first, _InputIterator __last, const _Compare &amp; __x, const _Sequence &amp; __s) [inline]</h3>
<p>Builds a queue from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__x</i> A comparison functor describing a strict weak ordering.
<br/>
<i>__s</i> An initial sequence with which to start.</p>
<p>Begins by copying <i>__s</i>, inserting a copy of the elements from <i></i>[first,last) into the copy of <i>__s</i>, then ordering the copy according to <i>__x</i>.</p>

<p>For more information on function objects, see the documentation on <b>functor base classes</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; bool <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::empty () const [inline], [nodiscard]</h3>
<p>Returns true if the queue is empty.</p>
<p>Referenced by <b>__gnu_parallel::multiseq_partition()</b>, and <b>__gnu_parallel::multiseq_selection()</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; void <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::pop () [inline]</h3>
<p>Removes first element. This is a typical queue operation. It shrinks the queue by one. The time complexity of the operation depends on the underlying sequence.</p>

<p>Note that no data is returned, and if the first element's data is needed, it should be retrieved before pop() is called.</p>
<p>Referenced by <b>__gnu_parallel::multiseq_partition()</b>, and <b>__gnu_parallel::multiseq_selection()</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; void <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::push (const value_type &amp; __x) [inline]</h3>
<p>Add data to the queue.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical queue operation. The time complexity of the operation depends on the underlying sequence.</p>
<p>Referenced by <b>__gnu_parallel::multiseq_partition()</b>, and <b>__gnu_parallel::multiseq_selection()</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; size_type <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::size () const [inline]</h3>
<p>Returns the number of elements in the queue.</p> <h3>template&lt;typename _Tp, typename _Sequence = vector&lt;_Tp&gt;, typename _Compare = less&lt;typename _Sequence::value_type&gt;&gt; const_reference <b>std::priority_queue</b>&lt; _Tp, _Sequence, _Compare &gt;::top () const [inline]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the queue.</p>
<p>Referenced by <b>__gnu_parallel::multiseq_partition()</b>, and <b>__gnu_parallel::multiseq_selection()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
