---
title: "std::regex_token_iterator(3)"
name: "std-regex_token_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-regex_token_iterator/"
description: "std::regex_token_iterator< _Bi_iter, _Ch_type, _Rx_traits >"
---

<p>std::regex_token_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::ptrdiff_t difference_type
typedef std::forward_iterator_tag iterator_category
typedef const value_type * pointer
typedef const value_type &amp; reference
typedef basic_regex&lt; _Ch_type, _Rx_traits &gt; regex_type
typedef sub_match&lt; _Bi_iter &gt; value_type</code></pre><h3>Public Member Functions</h3><p>regex_token_iterator () Default constructs a regex_token_iterator. template&lt;std::size_t _Nm&gt; regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp;__re, const int(&amp;__submatches)[_Nm], regex_constants::match_flag_type __m=regex_constants::match_default) regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp;__re, const std::vector&lt; int &gt; &amp;__submatches, regex_constants::match_flag_type __m=regex_constants::match_default) regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp;__re, initializer_list&lt; int &gt; __submatches, regex_constants::match_flag_type __m=regex_constants::match_default) regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp;__re, int __submatch=0, regex_constants::match_flag_type __m=regex_constants::match_default) template&lt;std::size_t _Nm&gt; regex_token_iterator (_Bi_iter, _Bi_iter, const regex_type &amp;&amp;, const int(&amp;)[_Nm], regex_constants::match_flag_type=regex_constants::match_default)=delete regex_token_iterator (_Bi_iter, _Bi_iter, const regex_type &amp;&amp;, const std::vector&lt; int &gt; &amp;, regex_constants::match_flag_type=regex_constants::match_default)=delete regex_token_iterator (_Bi_iter, _Bi_iter, const regex_type &amp;&amp;, initializer_list&lt; int &gt;, regex_constants::match_flag_type=regex_constants::match_default)=delete regex_token_iterator (_Bi_iter, _Bi_iter, const regex_type &amp;&amp;, int=0, regex_constants::match_flag_type=regex_constants::match_default)=delete regex_token_iterator (const regex_token_iterator &amp;__rhs) Copy constructs a regex_token_iterator. bool operator!= (const regex_token_iterator &amp;__rhs) const Compares a regex_token_iterator to another for inequality. const value_type &amp; operator* () const Dereferences a regex_token_iterator. regex_token_iterator &amp; operator++ () Increments a regex_token_iterator. regex_token_iterator operator++ (int) Postincrements a regex_token_iterator. const value_type * operator-&gt; () const Selects a regex_token_iterator member. regex_token_iterator &amp; operator= (const regex_token_iterator &amp;__rhs) Assigns a regex_token_iterator to another. bool operator== (const regex_token_iterator &amp;__rhs) const Compares a regex_token_iterator to another for equality.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt;</h3>
<p>class std::regex_token_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;&quot;Iterates over submatches in a range (or <i>splits</i> a text string).</p>

<p>The purpose of this iterator is to enumerate all, or all specified, matches of a regular expression within a text range. The dereferenced value of an iterator of this class is a std::sub_match object.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator () [inline]</h3>
<p>Default constructs a regex_token_iterator. A default-constructed regex_token_iterator is a singular iterator that will compare equal to the one-past-the-end value for any iterator of the same type.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp; __re, int __submatch = 0, <b>regex_constants::match_flag_type</b> __m = <b>regex_constants::match_default</b><b>)</b> [inline]<b></b></h3>
<p>Constructs a regex_token_iterator...</p>
<p><b>Parameters</b></p>
<p><i>__a</i> [IN] The start of the text to search.
<br/>
<i>__b</i> [IN] One-past-the-end of the text to search.
<br/>
<i>__re</i> [IN] The regular expression to search for.
<br/>
<i>__submatch</i> [IN] Which submatch to return. There are some special values for this parameter:</p><ul> <li>-1 each enumerated subexpression does NOT match the regular expression (aka field splitting)</li> <li>0 the entire string matching the subexpression is returned for each match within the text.</li> <li>&gt;0 enumerates only the indicated subexpression from a match within the text.</li>
</ul>
<p><i>__m</i> [IN] Policy flags for match rules.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp; __re, const <b>std::vector</b>&lt; int &gt; &amp; __submatches, <b>regex_constants::match_flag_type</b> __m = <b>regex_constants::match_default</b><b>)</b> [inline]<b></b></h3>
<p>Constructs a regex_token_iterator...</p>
<p><b>Parameters</b></p>
<p><i>__a</i> [IN] The start of the text to search.
<br/>
<i>__b</i> [IN] One-past-the-end of the text to search.
<br/>
<i>__re</i> [IN] The regular expression to search for.
<br/>
<i>__submatches</i> [IN] A list of subexpressions to return for each regular expression match within the text.
<br/>
<i>__m</i> [IN] Policy flags for match rules.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp; __re, <b>initializer_list</b>&lt; int &gt; __submatches, <b>regex_constants::match_flag_type</b> __m = <b>regex_constants::match_default</b><b>)</b> [inline]<b></b></h3>
<p>Constructs a regex_token_iterator...</p>
<p><b>Parameters</b></p>
<p><i>__a</i> [IN] The start of the text to search.
<br/>
<i>__b</i> [IN] One-past-the-end of the text to search.
<br/>
<i>__re</i> [IN] The regular expression to search for.
<br/>
<i>__submatches</i> [IN] A list of subexpressions to return for each regular expression match within the text.
<br/>
<i>__m</i> [IN] Policy flags for match rules.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;std::size_t _Nm&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator (_Bi_iter __a, _Bi_iter __b, const regex_type &amp; __re, const int(&amp;) __submatches[_Nm], <b>regex_constants::match_flag_type</b> __m = <b>regex_constants::match_default</b><b>)</b> [inline]<b></b></h3>
<p>Constructs a regex_token_iterator...</p>
<p><b>Parameters</b></p>
<p><i>__a</i> [IN] The start of the text to search.
<br/>
<i>__b</i> [IN] One-past-the-end of the text to search.
<br/>
<i>__re</i> [IN] The regular expression to search for.
<br/>
<i>__submatches</i> [IN] A list of subexpressions to return for each regular expression match within the text.
<br/>
<i>__m</i> [IN] Policy flags for match rules.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::regex_token_iterator (const regex_token_iterator&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; __rhs) [inline]</h3>
<p>Copy constructs a regex_token_iterator.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> [IN] A regex_token_iterator to copy.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; bool <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator!= (const <b>regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; __rhs) const [inline]</h3>
<p>Compares a regex_token_iterator to another for inequality.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; const value_type &amp; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator* () const [inline]</h3>
<p>Dereferences a regex_token_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_token_iterator</b> &amp; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator++ ()</h3>
<p>Increments a regex_token_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_token_iterator</b> <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator++ (int ) [inline]</h3>
<p>Postincrements a regex_token_iterator.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; const value_type * <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator-&gt; () const [inline]</h3>
<p>Selects a regex_token_iterator member.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>regex_token_iterator</b> &amp; <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator= (const <b>regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; __rhs)</h3>
<p>Assigns a regex_token_iterator to another.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> [IN] A regex_token_iterator to copy.</p> <h3>template&lt;typename _Bi_iter, typename _Ch_type = typename iterator_traits&lt;_Bi_iter&gt;::value_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; bool <b>std::regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt;::operator== (const <b>regex_token_iterator</b>&lt; _Bi_iter, _Ch_type, _Rx_traits &gt; &amp; __rhs) const</h3>
<p>Compares a regex_token_iterator to another for equality.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
