---
title: "std::money_get(3)"
name: "std-money_get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-money_get/"
description: "std::money_get< _CharT, _InIter > – Primary class template money_get."
---

<p>std::money_get&lt; _CharT, _InIter &gt; – Primary class template money_get.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef _InIter iter_type
Public typedefs. typedef basic_string&lt; _CharT &gt; string_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>money_get (size_t __refs=0) Constructor performs initialization. template&lt;bool _Intl&gt; _GLIBCXX_BEGIN_NAMESPACE_LDBL_OR_CXX11 _InIter _M_extract (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, string &amp;__units) const iter_type get (iter_type __s, iter_type __end, bool __intl, ios_base &amp;__io, ios_base::iostate &amp;__err, long double &amp;__units) const Read and parse a monetary value. iter_type get (iter_type __s, iter_type __end, bool __intl, ios_base &amp;__io, ios_base::iostate &amp;__err, string_type &amp;__digits) const Read and parse a monetary value.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~money_get () Destructor. template&lt;bool _Intl&gt; iter_type _M_extract (iter_type __s, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, string &amp;__digits) const virtual iter_type do_get (iter_type __s, iter_type __end, bool __intl, ios_base &amp;__io, ios_base::iostate &amp;__err, long double &amp;__units) const Read and parse a monetary value. virtual iter_type do_get (iter_type __s, iter_type __end, bool __intl, ios_base &amp;__io, ios_base::iostate &amp;__err, string_type &amp;__digits) const Read and parse a monetary value.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _InIter&gt;</h3>
<p>class std::money_get&lt; _CharT, _InIter &gt;&quot;Primary class template money_get.</p>
<p>This facet encapsulates the code to parse and return a monetary amount from a string.</p>

<p>The money_get template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the money_get facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _CharT <b>std::money_get</b>&lt; _CharT, _InIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _InIter <b>std::money_get</b>&lt; _CharT, _InIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef <b>basic_string</b>&lt;_CharT&gt; <b>std::money_get</b>&lt; _CharT, _InIter &gt;::string_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>std::money_get</b>&lt; _CharT, _InIter &gt;::money_get (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>std::money_get</b>&lt; _CharT, _InIter &gt;::~<b>money_get</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::money_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __s, <b>iter_type</b> __end, bool __intl, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long double &amp; __units) const [protected], [virtual]</h3>
<p>Read and parse a monetary value. This function reads and parses characters representing a monetary value. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for details.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>.</p>
<p>Referenced by <b>get()</b>, and <b>get()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::money_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __s, <b>iter_type</b> __end, bool __intl, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, <b>string_type</b> &amp; __digits) const [protected], [virtual]</h3>
<p>Read and parse a monetary value. This function reads and parses characters representing a monetary value. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for details.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::use_facet()</b>, and <b>std::__ctype_abstract_base&lt; _CharT &gt;::widen()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::money_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __s, <b>iter_type</b> __end, bool __intl, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long double &amp; __units) const [inline]</h3>
<p>Read and parse a monetary value. This function reads characters from <i>__s</i>, interprets them as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and returns the result in <i>units</i> as an integral value moneypunct::frac_digits() * the actual amount. For example, the string $10.01 in a US locale would store 1001 in <i>units</i>.</p>

<p>Any characters not part of a valid money amount are not consumed.</p>

<p>If a money value cannot be parsed from the input stream, sets err=(err|io.failbit). If the stream is consumed before finishing parsing, sets err=(err|io.failbit|io.eofbit). <i>units</i> is unchanged if parsing fails.</p>

<p>This function works by returning the result of do_get().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Start of characters to parse.
<br/>
<i>__end</i> End of characters to parse.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__err</i> Error field to set if parsing fails.
<br/>
<i>__units</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator referencing first character beyond valid money amount.</p>
<p>References <b>do_get()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::money_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __s, <b>iter_type</b> __end, bool __intl, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, <b>string_type</b> &amp; __digits) const [inline]</h3>
<p>Read and parse a monetary value. This function reads characters from <i>__s</i>, interprets them as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and returns the result in <i>digits</i>. For example, the string $10.01 in a US locale would store 1001 in <i>digits</i>.</p>

<p>Any characters not part of a valid money amount are not consumed.</p>

<p>If a money value cannot be parsed from the input stream, sets err=(err|io.failbit). If the stream is consumed before finishing parsing, sets err=(err|io.failbit|io.eofbit).</p>

<p>This function works by returning the result of do_get().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Start of characters to parse.
<br/>
<i>__end</i> End of characters to parse.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__err</i> Error field to set if parsing fails.
<br/>
<i>__digits</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator referencing first character beyond valid money amount.</p>
<p>References <b>do_get()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>locale::id</b> <b>std::money_get</b>&lt; _CharT, _InIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
