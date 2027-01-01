---
title: "std::money_put(3)"
name: "std-money_put"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-money_put/"
description: "std::money_put< _CharT, _OutIter > – Primary class template money_put."
---

<p>std::money_put&lt; _CharT, _OutIter &gt; – Primary class template money_put.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef _OutIter iter_type
Public typedefs. typedef basic_string&lt; _CharT &gt; string_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>money_put (size_t __refs=0) Constructor performs initialization. template&lt;bool _Intl&gt; _OutIter _M_insert (iter_type __s, ios_base &amp;__io, char_type __fill, const string_type &amp;__digits) const iter_type put (iter_type __s, bool __intl, ios_base &amp;__io, char_type __fill, const string_type &amp;__digits) const Format and output a monetary value. iter_type put (iter_type __s, bool __intl, ios_base &amp;__io, char_type __fill, long double __units) const Format and output a monetary value.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~money_put () Destructor. template&lt;bool _Intl&gt; iter_type _M_insert (iter_type __s, ios_base &amp;__io, char_type __fill, const string_type &amp;__digits) const virtual iter_type do_put (iter_type __s, bool __intl, ios_base &amp;__io, char_type __fill, const string_type &amp;__digits) const Format and output a monetary value. virtual iter_type do_put (iter_type __s, bool __intl, ios_base &amp;__io, char_type __fill, long double __units) const Format and output a monetary value.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt;</h3>
<p>class std::money_put&lt; _CharT, _OutIter &gt;&quot;Primary class template money_put.</p>
<p>This facet encapsulates the code to format and output a monetary amount.</p>

<p>The money_put template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the money_put facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _CharT <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _OutIter <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef <b>basic_string</b>&lt;_CharT&gt; <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::string_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::money_put (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::~<b>money_put</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, bool __intl, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const <b>string_type</b> &amp; __digits) const [protected], [virtual]</h3>
<p>Format and output a monetary value. This function formats <i>digits</i> as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and writes the resulting characters to <i>__s</i>. For example, the string 1001 in a US locale would write $10.01 to <i>__s</i>.</p>

<p>This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>put().</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__digits</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, bool __intl, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long double __units) const [protected], [virtual]</h3>
<p>Format and output a monetary value. This function formats <i>units</i> as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and writes the resulting characters to <i>__s</i>. For example, the value 1001 in a US locale would write $10.01 to <i>__s</i>.</p>

<p>This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>put().</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__units</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>std::ios_base::getloc()</b>, <b>std::use_facet()</b>, and <b>std::__ctype_abstract_base&lt; _CharT &gt;::widen()</b>.</p>
<p>Referenced by <b>put()</b>, and <b>put()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, bool __intl, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const <b>string_type</b> &amp; __digits) const [inline]</h3>
<p>Format and output a monetary value. This function formats <i>digits</i> as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and writes the resulting characters to <i>__s</i>. For example, the string 1001 in a US locale would write $10.01 to <i>__s</i>.</p>

<p>This function works by returning the result of do_put().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__digits</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>do_put()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, bool __intl, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long double __units) const [inline]</h3>
<p>Format and output a monetary value. This function formats <i>units</i> as a monetary value according to moneypunct and ctype facets retrieved from io.getloc(), and writes the resulting characters to <i>__s</i>. For example, the value 1001 in a US locale would write $10.01 to <i>__s</i>.</p>

<p>This function works by returning the result of do_put().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__intl</i> Parameter to use_facet&lt;moneypunct&lt;CharT,intl&gt; &gt;.
<br/>
<i>__io</i> Source of facets and io state.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__units</i> Place to store result of parsing.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>do_put()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>locale::id</b> <b>std::money_put</b>&lt; _CharT, _OutIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
