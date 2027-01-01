---
title: "std::time_put(3)"
name: "std-time_put"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-time_put/"
description: "std::time_put< _CharT, _OutIter > – Primary class template time_put."
---

<p>std::time_put&lt; _CharT, _OutIter &gt; – Primary class template time_put.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet.</p><p>Inherited by std::time_put_byname&lt; _CharT, _OutIter &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef _OutIter iter_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>time_put (size_t __refs=0) Constructor performs initialization. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, const tm *__tm, char __format, char __mod=0) const Format and output a time or date. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, const tm *__tm, const _CharT *__beg, const _CharT *__end) const Format and output a time or date.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~time_put () Destructor. virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, const tm *__tm, char __format, char __mod) const Format and output a time or date.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt;</h3>
<p>class std::time_put&lt; _CharT, _OutIter &gt;&quot;Primary class template time_put.</p>
<p>This facet encapsulates the code to format and output dates and times according to formats used by strftime().</p>

<p>The time_put template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the time_put facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _CharT <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _OutIter <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::time_put (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::~<b>time_put</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const tm * __tm, char __format, char __mod) const [protected], [virtual]</h3>
<p>Format and output a time or date. This function formats the data in struct tm according to the provided format char and optional modifier. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>put() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__io</i> Source of locale.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__tm</i> Struct tm with date and time info to format.
<br/>
<i>__format</i> Format char.
<br/>
<i>__mod</i> Optional modifier char.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::use_facet()</b>, and <b>std::__ctype_abstract_base&lt; _CharT &gt;::widen()</b>.</p>
<p>Referenced by <b>put()</b>, and <b>put()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const tm * __tm, char __format, char __mod = 0) const [inline]</h3>
<p>Format and output a time or date. This function formats the data in struct tm according to the provided format char and optional modifier. The format and modifier are interpreted as by strftime(). It does so by returning time_put::do_put().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__io</i> Source of locale.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__tm</i> Struct tm with date and time info to format.
<br/>
<i>__format</i> Format char.
<br/>
<i>__mod</i> Optional modifier char.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>do_put()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const tm * __tm, const _CharT * __beg, const _CharT * __end) const</h3>
<p>Format and output a time or date. This function formats the data in struct tm according to the provided format string. The format string is interpreted as by strftime().</p>

<p><b>Parameters</b></p>
<p><i>__s</i> The stream to write to.
<br/>
<i>__io</i> Source of locale.
<br/>
<i>__fill</i> char_type to use for padding.
<br/>
<i>__tm</i> Struct tm with date and time info to format.
<br/>
<i>__beg</i> Start of format string.
<br/>
<i>__end</i> End of format string.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>do_put()</b>, <b>std::__ctype_abstract_base&lt; _CharT &gt;::narrow()</b>, and <b>std::use_facet()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>locale::id</b> <b>std::time_put</b>&lt; _CharT, _OutIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
