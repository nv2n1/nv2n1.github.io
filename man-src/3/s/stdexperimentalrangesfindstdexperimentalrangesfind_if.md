---
title: "stdexperimentalrangesfindstdexperimentalrangesfind_if(3)"
name: "stdexperimentalrangesfindstdexperimentalrangesfind_if"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalrangesfindstdexperimentalrangesfind_if/"
description: "std::experimental::ranges::find,std::experimental::ranges::find_if, – std::experimental::ranges::find,std::experimental::ranges::find_if,"
---

<p>std::experimental::ranges::find,std::experimental::ranges::find_if, &#8211; std::experimental::ranges::find,std::experimental::ranges::find_if,</p>
<h2>Synopsis</h2>
<pre><code>Defined in header &lt;experimental/ranges/algorithm&gt;
template&lt; InputIterator I, Sentinel&lt;I&gt; S, class T, class Proj =
ranges::identity &gt;</code></pre>
<p>requires IndirectRelation&lt;ranges::equal_to&lt;&gt;, projected&lt;I, Proj&gt;,&nbsp;&nbsp;&nbsp;&nbsp;<code>(1)</code>&nbsp;(ranges TS)<br/>
const T*&gt; I find(I first, S last, const T &amp;value, Proj proj = Proj{});</p>
<p>template &lt;InputRange R, class T, class Proj = ranges::identity&gt;<br/>
requires IndirectRelation&lt;ranges::equal_to&lt;&gt;,<br/>
projected&lt;ranges::iterator_t&lt;R&gt;, Proj&gt;, const T*&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(2)</code>&nbsp;(ranges TS) ranges::safe_iterator_t&lt;R&gt; find(R &amp;&amp;r, const T &amp;value, Proj proj =</p>
<p>                                                           Proj{});</p>
<p>template &lt;InputIterator I, Sentinel&lt;I&gt; S, class Proj =</p>
<p>                                              ranges::identity,<br/>
          (3)(ranges TS)</p>
<p>              IndirectUnaryPredicate&lt;projected&lt;I, Proj&gt;&gt;<br/>
                  Pred&gt;<br/>
I find_if(I first, S last, Pred pred, Proj proj = Proj{});</p>
<p>template &lt;InputRange R, class Proj = ranges::identity,<br/>
IndirectUnaryPredicate&lt;projected&lt;ranges::iterator_t&lt;R&gt;, Proj&gt;&gt;&nbsp;Pred<br/>
&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(4)</code>&nbsp;(ranges TS) ranges::safe_iterator_t&lt;R&gt; find_if(R&amp;&amp; r, Pred pred, Proj proj =</p>
<p>Proj{});</p>
<p>template&lt; InputIterator I, Sentinel&lt;I&gt; S, class Proj =</p>
<p>ranges::identity,<br/>
(5) (ranges TS)</p>
<p>IndirectUnaryPredicate&lt;projected&lt;I, Proj&gt;&gt; Pred &gt;<br/>
I find_if_not(I first, S last, Pred pred, Proj proj = Proj{});</p>
<p>template&lt; InputRange R, class Proj = ranges::identity,<br/>
IndirectUnaryPredicate&lt;projected&lt;ranges::iterator_t&lt;R&gt;, Proj&gt;&gt;&nbsp;Pred<br/>
&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(6)</code>&nbsp;(ranges TS) </p>
<pre><code>ranges::safe_iterator_t&lt;R&gt; find_if_not(R&amp;&amp; r, Pred pred, Proj proj =
Proj{});</code></pre>
<p>Returns the first element in the range&nbsp;[first, last)&nbsp;that satisfies specific<br/>
criteria:<br/>
1)&nbsp;find searches for an element whose projected value is equal to value&nbsp;(i.e., value<br/>
==&nbsp;ranges::invoke(proj,&nbsp;*i)).<br/>
3)&nbsp;find_if searches for an element for whose projected value predicate p returns<br/>
true&nbsp;(i.e., ranges::invoke(pred, ranges::invoke(proj,&nbsp;*i)))&nbsp;is true).<br/>
5)&nbsp;find_if_not searches for an element for whose projected value predicate q returns<br/>
false&nbsp;(i.e., ranges::invoke(pred, ranges::invoke(proj,&nbsp;*i)))&nbsp;is false).<br/>
2,4,6)&nbsp;Same as&nbsp;(1,3,5), but uses r as the source range, as if using ranges::begin(r)<br/>
as first and ranges::end(r)&nbsp;as last.<br/>
Notwithstanding the declarations depicted above, the actual number and order of<br/>
template parameters for algorithm declarations is unspecified. Thus, if explicit<br/>
template arguments are used when calling an algorithm, the program is probably<br/>
non-portable. </p>
<h2>Parameters</h2>
<p>first, last &#8211; the range of elements to examine<br/>
r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; the range of elements to examine<br/>
value&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; value to compare the projected elements to<br/>
pred&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; predicate to apply to the projected elements<br/>
proj&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&#8211; projection to apply to the elements</p>
<h2>Return value</h2>
<p>Iterator to the first element satisfying the condition. If no such element is found,<br/>
returns an iterator that compares equal to last. </p>
<h2>Complexity</h2>
<p>At most last &#8211; first applications of the predicate and projection.</p>
<h2>Possible implementation</h2>
<h2>First version</h2>
<p>template&lt;&nbsp;InputIterator I, Sentinel&lt;I&gt;&nbsp;S, class T, class Proj&nbsp;=&nbsp;ranges::identity&nbsp;&gt;<br/>
&nbsp;&nbsp;requires IndirectRelation&lt;ranges::equal_to&lt;&gt;, projected&lt;I, Proj&gt;, const T*&gt;<br/>
I find(I first, S last, const T&amp;&nbsp;value, Proj proj&nbsp;=&nbsp;Proj{})<br/>
{<br/>
&nbsp;for&nbsp;(;&nbsp;first&nbsp;!=&nbsp;last;&nbsp;++first)&nbsp;{<br/>
&nbsp;&nbsp;if&nbsp;(ranges::invoke(proj,&nbsp;*first)&nbsp;==&nbsp;value)&nbsp;break;<br/>
&nbsp;}<br/>
&nbsp;return first;<br/>
}</p>
<h2>Second version</h2>
<p>template&lt;&nbsp;InputIterator I, Sentinel&lt;I&gt;&nbsp;S, class Proj&nbsp;=&nbsp;ranges::identity,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;IndirectUnaryPredicate&lt;projected&lt;I, Proj&gt;&gt;&nbsp;Pred&nbsp;&gt;<br/>
I find_if(I first, S last, Pred pred, Proj proj&nbsp;=&nbsp;Proj{})<br/>
{<br/>
&nbsp;for&nbsp;(;&nbsp;first&nbsp;!=&nbsp;last;&nbsp;++first)&nbsp;{<br/>
&nbsp;&nbsp;if&nbsp;(ranges::invoke(pred, ranges::invoke(proj,&nbsp;*first)))&nbsp;break;<br/>
&nbsp;}<br/>
&nbsp;return first;<br/>
}<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Third version<br/>
template&lt;&nbsp;InputIterator I, Sentinel&lt;I&gt;&nbsp;S, class Proj&nbsp;=&nbsp;ranges::identity,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;IndirectUnaryPredicate&lt;projected&lt;I, Proj&gt;&gt;&nbsp;Pred&nbsp;&gt;<br/>
I find_if_not(I first, S last, Pred pred, Proj proj&nbsp;=&nbsp;Proj{})<br/>
{<br/>
&nbsp;for&nbsp;(;&nbsp;first&nbsp;!=&nbsp;last;&nbsp;++first)&nbsp;{<br/>
&nbsp;&nbsp;if&nbsp;(!ranges::invoke(pred, ranges::invoke(proj,&nbsp;*first)))&nbsp;break;<br/>
&nbsp;}<br/>
&nbsp;return first;<br/>
}</p>
<h2>Example</h2>
<p>&nbsp;This section is incomplete<br/>
&nbsp;Reason: no example </p>
<h2>See also</h2>
<p>find<br/>
find_if&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;finds the first element satisfying specific criteria<br/>
find_if_not&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
<i>(C++11)</i><br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;finds the first two adjacent items that are equal&nbsp;(or satisfy a given<br/>
adjacent_find predicate)<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
find_end&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;finds the last sequence of elements in a certain range<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
find_first_of searches for any one of a set of elements<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
mismatch&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;finds the first position where two ranges differ<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i><br/>
search&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;searches for a range of elements<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> </p>
