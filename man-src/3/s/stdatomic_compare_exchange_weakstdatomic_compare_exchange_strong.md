---
title: "stdatomic_compare_exchange_weakstdatomic_compare_exchange_strong(3)"
name: "stdatomic_compare_exchange_weakstdatomic_compare_exchange_strong"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdatomic_compare_exchange_weakstdatomic_compare_exchange_strong/"
description: "std::atomic_compare_exchange_weak,std::atomic_compare_exchange_strong, – std::atomic_compare_exchange_weak,std::atomic_compare_exchange_strong,"
---

<p>std::atomic_compare_exchange_weak,std::atomic_compare_exchange_strong, &#8211; std::atomic_compare_exchange_weak,std::atomic_compare_exchange_strong,</p>
<h2>Synopsis</h2>
<p>&nbsp;&nbsp;&nbsp;Defined in header&nbsp;&lt;atomic&gt;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool atomic_compare_exchange_weak(<br/>
&nbsp;&nbsp;&nbsp;std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired&nbsp;)&nbsp;noexcept;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool atomic_compare_exchange_weak(<br/>
&nbsp;&nbsp;&nbsp;volatile std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired&nbsp;)&nbsp;noexcept;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool atomic_compare_exchange_strong(<br/>
&nbsp;&nbsp;&nbsp;std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired&nbsp;)&nbsp;noexcept;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool atomic_compare_exchange_strong(<br/>
&nbsp;&nbsp;&nbsp;volatile std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired&nbsp;)&nbsp;noexcept;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool<br/>
&nbsp;&nbsp;&nbsp;atomic_compare_exchange_weak_explicit(<br/>
&nbsp;&nbsp;&nbsp;std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(1)</code>&nbsp;(since<br/>
&nbsp;&nbsp;&nbsp;expected,&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C++11)<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order succ,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order fail&nbsp;)&nbsp;noexcept;<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;<br/>
&nbsp;&nbsp;&nbsp;bool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(2)</code>&nbsp;(since<br/>
&nbsp;&nbsp;&nbsp;atomic_compare_exchange_weak_explicit(&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C++11)<br/>
&nbsp;&nbsp;&nbsp;volatile std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order succ,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order fail&nbsp;)&nbsp;noexcept;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(3)</code>&nbsp;(since<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C++11)<br/>
&nbsp;&nbsp;&nbsp;bool<br/>
&nbsp;&nbsp;&nbsp;atomic_compare_exchange_strong_explicit(<br/>
&nbsp;&nbsp;&nbsp;std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order succ,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order fail&nbsp;)&nbsp;noexcept;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(4)</code>&nbsp;(since<br/>
&nbsp;&nbsp;&nbsp;template&lt;&nbsp;class T&nbsp;&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C++11)<br/>
&nbsp;&nbsp;&nbsp;bool<br/>
&nbsp;&nbsp;&nbsp;atomic_compare_exchange_strong_explicit(<br/>
&nbsp;&nbsp;&nbsp;volatile std::atomic&lt;T&gt;*&nbsp;obj,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type*<br/>
&nbsp;&nbsp;&nbsp;expected,<br/>
&nbsp;&nbsp;&nbsp;typename std::atomic&lt;T&gt;::value_type<br/>
&nbsp;&nbsp;&nbsp;desired,<br/>
&nbsp;&nbsp;&nbsp;std::memory_order succ, </p>
<pre><code>std::memory_order fail ) noexcept;</code></pre>
<p>&nbsp;&nbsp;&nbsp;Atomically compares the<br/>
&nbsp;&nbsp;&nbsp;object representation<br/>
&nbsp;&nbsp;&nbsp;<i>(until C++20)</i><br/>
&nbsp;&nbsp;&nbsp;value representation<br/>
&nbsp;&nbsp;&nbsp;<i>(since C++20)</i>&nbsp;of the object pointed to by obj with that of the object pointed to by<br/>
&nbsp;&nbsp;&nbsp;expected, and if those are bitwise-equal, replaces the former with desired&nbsp;(performs<br/>
&nbsp;&nbsp;&nbsp;read-modify-write operation). Otherwise, loads the actual value pointed to by obj<br/>
&nbsp;&nbsp;&nbsp;into&nbsp;*expected&nbsp;(performs load operation). Copying is performed as if by std::memcpy.<br/>
&nbsp;&nbsp;&nbsp;The memory models for the read-modify-write and load operations are succ and fail<br/>
&nbsp;&nbsp;&nbsp;respectively. The&nbsp;(1-2)&nbsp;versions use std::memory_order_seq_cst by default.<br/>
&nbsp;&nbsp;&nbsp;These functions are defined in terms of member functions of std::atomic:<br/>
&nbsp;&nbsp;&nbsp;1)&nbsp;obj-&gt;compare_exchange_weak(*expected, desired)<br/>
&nbsp;&nbsp;&nbsp;2)&nbsp;obj-&gt;compare_exchange_strong(*expected, desired)<br/>
&nbsp;&nbsp;&nbsp;3)&nbsp;obj-&gt;compare_exchange_weak(*expected, desired, succ, fail)<br/>
&nbsp;&nbsp;&nbsp;4)&nbsp;obj-&gt;compare_exchange_strong(*expected, desired, succ, fail) </p>
<h2>Parameters</h2>
<p>&nbsp;&nbsp;&nbsp;obj&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; pointer to the atomic object to test and modify<br/>
&nbsp;&nbsp;&nbsp;expected &#8211; pointer to the value expected to be found in the atomic object<br/>
&nbsp;&nbsp;&nbsp;desired&nbsp;&nbsp;&#8211; the value to store in the atomic object if it is as expected<br/>
&nbsp;&nbsp;&nbsp;succ&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; the memory synchronization ordering for the read-modify-write operation<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if the comparison succeeds. All values are permitted.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the memory synchronization ordering for the load operation if the<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;comparison fails. Cannot be std::memory_order_release or<br/>
&nbsp;&nbsp;&nbsp;fail&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; std::memory_order_acq_rel<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;and cannot specify stronger ordering than succ<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(until C++17)</i></p>
<h2>Return value</h2>
<p>&nbsp;&nbsp;&nbsp;The result of the comparison: true if&nbsp;*obj was equal to&nbsp;*expected, false otherwise. </p>
<h2>Notes</h2>
<p>&nbsp;&nbsp;&nbsp;The weak forms&nbsp;(<code>(1)</code>&nbsp;and&nbsp;<code>(3)</code>)&nbsp;of the functions are allowed to fail spuriously, that<br/>
&nbsp;&nbsp;&nbsp;is, act as if&nbsp;*obj&nbsp;!=&nbsp;*expected even if they are equal. When a compare-and-exchange<br/>
&nbsp;&nbsp;&nbsp;is in a loop, the weak version will yield better performance on some platforms.<br/>
&nbsp;&nbsp;&nbsp;When a weak compare-and-exchange would require a loop and a strong one would not,<br/>
&nbsp;&nbsp;&nbsp;the strong one is preferable unless the object representation of T may include<br/>
&nbsp;&nbsp;&nbsp;padding bits,<br/>
&nbsp;&nbsp;&nbsp;<i>(until C++20)</i>&nbsp;trap bits, or offers multiple object representations for the same<br/>
&nbsp;&nbsp;&nbsp;value&nbsp;(e.g. floating-point NaN). In those cases, weak compare-and-exchange typically<br/>
&nbsp;&nbsp;&nbsp;works because it quickly converges on some stable object representation.<br/>
&nbsp;&nbsp;&nbsp;For a union with bits that participate in the value representations of some members<br/>
&nbsp;&nbsp;&nbsp;but not the others, compare-and-exchange might always fail because such padding bits<br/>
&nbsp;&nbsp;&nbsp;have indeterminate values when they do not participate in the value representation<br/>
&nbsp;&nbsp;&nbsp;of the active member.<br/>
&nbsp;&nbsp;&nbsp;Padding bits that never participate in an object&#8217;s value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++20)</i><br/>
&nbsp;&nbsp;&nbsp;representation are ignored. </p>
<h2>Example</h2>
<p>&nbsp;&nbsp;&nbsp;compare and exchange operations are often used as basic building blocks of lockfree<br/>
&nbsp;&nbsp;&nbsp;data structures<br/>
&nbsp;&nbsp;&nbsp; // Run this code </p>
<pre><code>#include &lt;atomic&gt;
template &lt;class T&gt;
struct node
{
    T data;
    node *next;
    node(const T &amp;data)
        : data(data), next(nullptr)
    {
    }
};
template &lt;class T&gt;
class stack
{
    std::atomic&lt;node&lt;T&gt; *&gt; head;
  public:
    void push(const T &amp;data)
    {
        node&lt;T&gt; *new_node = new node&lt;T&gt;(data);
        // put the current value of head into new_node-&gt;next
        new_node-&gt;next = head.load(std::memory_order_relaxed);
        // now make new_node the new head, but if the head
        // is no longer what's stored in new_node-&gt;next
        // (some other thread must have inserted a node just now)
        // then put that new head into new_node-&gt;next and try again
        while (!std::atomic_compare_exchange_weak_explicit(
            &amp;head,
            &amp;new_node-&gt;next,
            new_node,
            std::memory_order_release,
            std::memory_order_relaxed))
            ; // the body of the loop is empty
        // note: the above loop is not thread-safe in at least
        // GCC prior to 4.8.3 (bug 60272), clang prior to 2014-05-05 (bug 18899)
        // MSVC prior to 2014-03-17 (bug 819819). See member function version for workaround
    }
};
int main()
{
    stack&lt;int&gt; s;
    s.push(1);
    s.push(2);
    s.push(3);
}</code></pre>
<p>&nbsp;&nbsp;Defect reports<br/>
&nbsp;&nbsp;&nbsp;The following behavior-changing defect reports were applied retroactively to<br/>
&nbsp;&nbsp;&nbsp;previously published C++&nbsp;standards.<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;DR&nbsp;&nbsp;&nbsp;&nbsp;Applied to&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Behavior as published&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Correct behavior<br/>
&nbsp;&nbsp;&nbsp;P0558R1 C++11&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exact type match required because T is&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;T is deduced from the<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;deduced from multiple arguments&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;atomic argument only </p>
<h2>See also</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;atomically compares the value<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of the atomic object with<br/>
&nbsp;&nbsp;&nbsp;compare_exchange_weak&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-atomic argument and<br/>
&nbsp;&nbsp;&nbsp;compare_exchange_strong&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;performs atomic exchange if<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;equal or atomic load if not<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(public member</i>&nbsp;function of<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::atomic&lt;T&gt;)<br/>
&nbsp;&nbsp;&nbsp;atomic_exchange&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;atomically replaces the value<br/>
&nbsp;&nbsp;&nbsp;atomic_exchange_explicit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of the atomic object with<br/>
&nbsp;&nbsp;&nbsp;<i>(C++11)</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-atomic argument and returns<br/>
&nbsp;&nbsp;&nbsp;<i>(C++11)</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the old value of the atomic<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
&nbsp;&nbsp;&nbsp;std::atomic_compare_exchange_weak(std::shared_ptr)&nbsp;&nbsp;&nbsp;specializes atomic operations<br/>
&nbsp;&nbsp;&nbsp;std::atomic_compare_exchange_strong(std::shared_ptr)&nbsp;for std::shared_ptr<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> </p>
