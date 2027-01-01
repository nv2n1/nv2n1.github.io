---
title: "std::queue(3)"
name: "std-queue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-queue/"
description: "std::queue< _Tp, _Sequence > – A standard container giving FIFO behavior."
---

<p>std::queue&lt; _Tp, _Sequence &gt; – A standard container giving FIFO behavior.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_queue.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Sequence::const_reference const_reference
typedef _Sequence container_type
typedef _Sequence::reference reference
typedef _Sequence::size_type size_type
typedef _Sequence::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;typename _Seq = _Sequence, typename _Requires = typename enable_if&lt;is_default_constructible&lt;_Seq&gt;::value&gt;::type&gt; queue ()
Default constructor creates no elements. queue (_Sequence &amp;&amp;__c)
template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; queue (_Sequence &amp;&amp;__c, const _Alloc &amp;__a)
template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; queue (const _Alloc &amp;__a)
queue (const _Sequence &amp;__c)
template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; queue (const _Sequence &amp;__c, const _Alloc &amp;__a)
template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; queue (const queue &amp;__q, const _Alloc &amp;__a)
template&lt;typename _Alloc, typename _Requires = _Uses&lt;_Alloc&gt;&gt; queue (queue &amp;&amp;__q, const _Alloc &amp;__a)
reference back ()
const_reference back () const
template&lt;typename... _Args&gt; decltype(auto) emplace (_Args &amp;&amp;... __args)
bool empty () const
reference front ()
const_reference front () const
void pop ()
Removes first element. void push (const value_type &amp;__x)
Add data to the end of the queue. void push (value_type &amp;&amp;__x)
size_type size () const
void swap (queue &amp;__q) noexcept(__is_nothrow_swappable&lt; _Sequence &gt;::value)</code></pre><h3>Protected Attributes</h3><p>_Sequence c c is the underlying container.</p><h3>Friends</h3><pre><code>template&lt;typename _Tp1, typename _Seq1&gt; bool operator&lt; (const queue&lt; _Tp1, _Seq1 &gt; &amp;, const queue&lt; _Tp1, _Seq1 &gt; &amp;)
template&lt;typename _Tp1, typename _Seq1&gt; bool operator== (const queue&lt; _Tp1, _Seq1 &gt; &amp;, const queue&lt; _Tp1, _Seq1 &gt; &amp;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt;</h3>
<p>class std::queue&lt; _Tp, _Sequence &gt;&quot;A standard container giving FIFO behavior.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Sequence</i> Type of underlying sequence, defaults to deque&lt;_Tp&gt;.</p>
<p>Meets many of the requirements of a container, but does not define anything to do with iterators. Very few of the other standard container interfaces are defined.</p>

<p>This is not a true container, but an <i>adaptor</i>. It holds another container, and provides a wrapper interface to that container. The wrapper is what enforces strict first-in-first-out queue behavior.</p>

<p>The second template parameter defines the type of the underlying sequence/container. It defaults to std::deque, but it can be any type that supports front, back, push_back, and pop_front, such as std::list or an appropriate user-defined type.</p>

<p>Members not found in <i>normal</i> containers are container_type, which is a typedef for the second Sequence parameter, and push and pop, which are standard queue/FIFO operations.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; template&lt;typename _Seq = _Sequence, typename _Requires = typename enable_if&lt;is_default_constructible&lt;_Seq&gt;::value&gt;::type&gt; <b>std::queue</b>&lt; _Tp, _Sequence &gt;::queue () [inline]</h3>
<p>Default constructor creates no elements.</p>
<p>References <b>c</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; reference <b>std::queue</b>&lt; _Tp, _Sequence &gt;::back () [inline]</h3>
<p>Returns a read/write reference to the data at the last element of the queue.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; const_reference <b>std::queue</b>&lt; _Tp, _Sequence &gt;::back () const [inline]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the queue.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; bool <b>std::queue</b>&lt; _Tp, _Sequence &gt;::empty () const [inline], [nodiscard]</h3>
<p>Returns true if the queue is empty.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; reference <b>std::queue</b>&lt; _Tp, _Sequence &gt;::front () [inline]</h3>
<p>Returns a read/write reference to the data at the first element of the queue.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; const_reference <b>std::queue</b>&lt; _Tp, _Sequence &gt;::front () const [inline]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the queue.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; void <b>std::queue</b>&lt; _Tp, _Sequence &gt;::pop () [inline]</h3>
<p>Removes first element. This is a typical queue operation. It shrinks the queue by one. The time complexity of the operation depends on the underlying sequence.</p>

<p>Note that no data is returned, and if the first element's data is needed, it should be retrieved before pop() is called.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; void <b>std::queue</b>&lt; _Tp, _Sequence &gt;::push (const value_type &amp; __x) [inline]</h3>
<p>Add data to the end of the queue.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical queue operation. The function creates an element at the end of the queue and assigns the given data to it. The time complexity of the operation depends on the underlying sequence.</p>
<p>References <b>c</b>.</p> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; size_type <b>std::queue</b>&lt; _Tp, _Sequence &gt;::size () const [inline]</h3>
<p>Returns the number of elements in the queue.</p>
<p>References <b>c</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _Tp, typename _Sequence = deque&lt;_Tp&gt;&gt; _Sequence <b>std::queue</b>&lt; _Tp, _Sequence &gt;::c [protected]</h3>
<p>c is the underlying container.</p>
<p>Referenced by <b>queue()</b>, <b>back()</b>, <b>back()</b>, <b>empty()</b>, <b>front()</b>, <b>front()</b>, <b>std::operator&lt;()</b>, <b>std::operator==()</b>, <b>pop()</b>, <b>push()</b>, and <b>size()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
