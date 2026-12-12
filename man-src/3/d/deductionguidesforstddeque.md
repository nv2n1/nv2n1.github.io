---
title: "deductionguidesforstddeque(3)"
name: "deductionguidesforstddeque"
section: "3"
letter: "d"
url: "/docs/linux/man/3-deductionguidesforstddeque/"
description: "deductionguidesforstd::deque - deductionguidesforstd::deque"
---

deductionguidesforstd::deque - deductionguidesforstd::deque
<h2>Synopsis</h2>Defined in header &lt;deque&gt; 
template&lt; class InputIt, 
class Alloc = std::allocator&lt;typename std::iterator_traits&lt;InputIt&gt;::value_type&gt;&gt; <i>(since C++17)</i> 
deque(InputIt, InputIt, Alloc = Alloc()) 
-&gt; deque&lt;typename std::iterator_traits&lt;InputIt&gt;::value_type, Alloc&gt;; 

 
This deduction_guide is provided for deque to allow deduction from an iterator range. This overload only participates in overload resolution if InputIt satisfies LegacyInputIterator and Alloc satisfies Allocator. 
Note: the extent to which the library determines that a type does not satisfy LegacyInputIterator is unspecified, except that as a minimum integral types do not qualify as input iterators. Likewise, the extent to which it determines that a type does not satisfy Allocator is unspecified, except that as a minimum the member type Alloc::value_type must exist and the expression std::declval&lt;Alloc&amp;&gt;().allocate(std::size_t{}) must be well-formed when treated as an unevaluated operand. 

<h2>Example</h2>// Run this code 

 
&nbsp;&nbsp;#include &lt;deque&gt; 
&nbsp;&nbsp;#include &lt;vector&gt; 
&nbsp;&nbsp;int main() { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::vector&lt;int&gt; v = {1, 2, 3, 4}; 

 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// uses explicit deduction guide to deduce std::deque&lt;int&gt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::deque x(v.begin(), v.end()); 

 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// deduces std::deque&lt;std::vector&lt;int&gt;::iterator&gt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// first phase of overload resolution for list-initialization selects the candidate 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// synthesized from the initializer-list constructor; second phase is not performed and 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;// deduction guide has no effect 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::deque y{v.begin(), v.end()}; 
&nbsp;&nbsp;}
