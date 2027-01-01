---
title: "std::regex_iterator(3)"
name: "std-regex_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-regex_iterator/"
description: "std::regex_iterator< _Bi_iter, _Ch_type, _Rx_traits >"
---

<p>std::regex_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::ptrdiff_t difference_type
typedef std::forward_iterator_tag iterator_category
typedef const value_type * pointer
typedef const value_type &amp; reference
typedef basic_regex&lt; _Ch_type, _Rx_traits &gt; regex_type
typedef match_results&lt; _Bi_iter &gt; value_type</code></pre><h3>Public Member Functions</h3><p>regex_iterator ()=default Provides a singular iterator, useful for indicating one-past-the-end of a range. regex_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp;__re, regex_constants::match_flag_type __m=regex_constants::match_default) regex_iterator (_Bi_iter, _Bi_iter, const regex_type &amp;&amp;, regex_constants::match_flag_type=regex_constants::match_default)=delete regex_iterator (const regex_iterator &amp;)=default Copy constructs a regex_iterator. bool operator!= (const regex_iterator &amp;__rhs) const noexcept Tests the inequivalence of two regex iterators. const value_type &amp; operator* () const noexcept Dereferences a regex_iterator. regex_iterator &amp; operator++ () Increments a regex_iterator. regex_iterator operator++ (int) Postincrements a regex_iterator. const value_type * operator-&gt; () const noexcept Selects a regex_iterator member. regex_iterator &amp; operator= (const regex_iterator &amp;)=default Copy assigns one regex_iterator to another. bool operator== (const regex_iterator &amp;) const noexcept Tests the equivalence of two regex iterators.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt;</h3>
<p>class std::regex_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;&quot;An iterator adaptor that will provide repeated calls of regex_search over a range until no more matches remain.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_iterator () [default]</h3>
<p>Provides a singular iterator, useful for indicating one-past-the-end of a range.</p>
<p>Referenced by <b>std::regex_iterator&lt; const char * &gt;::regex_iterator()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp; __re, <b>regex_constants::match_flag_type</b> __m = <b>regex_constants::match_default</b><b>)</b> [inline]<b></b></h3>
<p>Constructs a regex_iterator...</p>
<p><b>Parameters</b></p>
<p><i>__a</i> [IN] The start of a text range to search.
<br/>
<i>__b</i> [IN] One-past-the-end of the text range to search.
<br/>
<i>__re</i> [IN] The regular expression to match.
<br/>
<i>__m</i> [IN] Policy flags for match rules.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_iterator (const regex_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; ) [default]</h3>
<p>Copy constructs a regex_iterator.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; bool <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator!= (const <b>regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; __rhs) const [inline], [noexcept]</h3>
<p>Tests the inequivalence of two regex iterators.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; const value_type &amp; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator* () const [inline], [noexcept]</h3>
<p>Dereferences a regex_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_iterator</b> &amp; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator++ ()</h3>
<p>Increments a regex_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_iterator</b> <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator++ (int ) [inline]</h3>
<p>Postincrements a regex_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; const value_type * <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator-&gt; () const [inline], [noexcept]</h3>
<p>Selects a regex_iterator member.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_iterator</b> &amp; <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator= (const <b>regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; ) [default]</h3>
<p>Copy assigns one regex_iterator to another.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; bool <b>std::regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator== (const <b>regex_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; ) const [noexcept]</h3>
<p>Tests the equivalence of two regex iterators.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
