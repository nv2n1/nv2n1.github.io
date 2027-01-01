---
title: "std::num_get(3)"
name: "std-num_get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-num_get/"
description: "std::num_get< _CharT, _InIter > – Primary class template num_get."
---

<p>std::num_get&lt; _CharT, _InIter &gt; – Primary class template num_get.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets.h&gt;</code></pre><p>Inherits std::locale::facet.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef _InIter iter_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>num_get (size_t __refs=0) Constructor performs initialization. template&lt;typename _ValueT&gt; _InIter _M_extract_int (_InIter __beg, _InIter __end, ios_base &amp;__io, ios_base::iostate &amp;__err, _ValueT &amp;__v) const iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, bool &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, void *&amp;__v) const Numeric parsing.</p><p>iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, long &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned short &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned int &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned long &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, long long &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned long long &amp;__v) const Numeric parsing.</p><p>iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, float &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, double &amp;__v) const Numeric parsing. iter_type get (iter_type __in, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, long double &amp;__v) const Numeric parsing.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~num_get () Destructor. iter_type _M_extract_float (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, string &amp;) const template&lt;typename _ValueT&gt; iter_type _M_extract_int (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, _ValueT &amp;) const template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, int &gt;::__type _M_find (const _CharT2 *, size_t __len, _CharT2 __c) const template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt;!__is_char&lt; _CharT2 &gt;::__value, int &gt;::__type _M_find (const _CharT2 *__zero, size_t __len, _CharT2 __c) const</p><p>virtual iter_type do_get (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, bool &amp;) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, long &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned short &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned int &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned long &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, long long &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, unsigned long long &amp;__v) const Numeric parsing. virtual iter_type do_get (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, float &amp;) const Numeric parsing. virtual iter_type do_get (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, double &amp;) const Numeric parsing. virtual iter_type do_get (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, long double &amp;) const Numeric parsing. virtual iter_type do_get (iter_type, iter_type, ios_base &amp;, ios_base::iostate &amp;, void *&amp;) const Numeric parsing.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _InIter&gt;</h3>
<p>class std::num_get&lt; _CharT, _InIter &gt;&quot;Primary class template num_get.</p>
<p>This facet encapsulates the code to parse and return a number from a string. It is used by the istream numeric extraction operators.</p>

<p>The num_get template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the num_get facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _CharT <b>std::num_get</b>&lt; _CharT, _InIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>std::num_get</b>&lt; _CharT, _InIter &gt;::num_get (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>std::num_get</b>&lt; _CharT, _InIter &gt;::~<b>num_get</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long long &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned int &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned long &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned long long &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned short &amp; __v) const [inline], [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, bool &amp; __v) const [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::boolalpha</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::flags()</b>, and <b>std::ios_base::goodbit</b>.</p>
<p>Referenced by <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>, and <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::get()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, double &amp; __v) const [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>, <b>std::ios_base::eofbit</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::reserve()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, float &amp; __v) const [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>, <b>std::ios_base::eofbit</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::reserve()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long double &amp; __v) const [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>, <b>std::ios_base::eofbit</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::reserve()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::num_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, void *&amp; __v) const [protected], [virtual]</h3>
<p>Numeric parsing. Parses the input stream into the variable <i>v</i>. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>References <b>std::ios_base::basefield</b>, <b>std::ios_base::flags()</b>, and <b>std::ios_base::hex</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, bool &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the bool <i>v</i>. It does so by calling num_get::do_get().</p>

<p>If ios_base::boolalpha is set, attempts to read ctype&lt;CharT&gt;::truename() or ctype&lt;CharT&gt;::falsename(). Sets <i>v</i> to true or false if successful. Sets err to ios_base::failbit if reading the string fails. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p>If ios_base::boolalpha is not set, proceeds as with reading a long, except if the value is 1, sets <i>v</i> to true, if the value is 0, sets <i>v</i> to false, and otherwise set err to ios_base::failbit.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p>
<p>Referenced by <b>std::basic_istream&lt; _CharT, _Traits &gt;::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, double &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>The input characters are parsed like the scanf g specifier. The matching type length modifier is also used.</p>

<p>The decimal point character used is numpunct::decimal_point(). Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, float &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>The input characters are parsed like the scanf g specifier. The matching type length modifier is also used.</p>

<p>The decimal point character used is numpunct::decimal_point(). Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long double &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>The input characters are parsed like the scanf g specifier. The matching type length modifier is also used.</p>

<p>The decimal point character used is numpunct::decimal_point(). Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, long long &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned int &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned long &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned long long &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, unsigned short &amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the integral variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>Parsing is affected by the flag settings in <i>io</i>.</p>

<p>The basic parse is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, parses like the scanf o specifier. Else if equal to ios_base::hex, parses like X specifier. Else if basefield equal to 0, parses like the i specifier. Otherwise, parses like d for signed and u for unsigned types. The matching type length modifier is also used.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __in, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, void *&amp; __v) const [inline]</h3>
<p>Numeric parsing. Parses the input stream into the pointer variable <i>v</i>. It does so by calling num_get::do_get().</p>

<p>The input characters are parsed like the scanf p specifier.</p>

<p>Digit grouping is interpreted according to numpunct::grouping() and numpunct::thousands_sep(). If the pattern of digit groups isn't consistent, sets err to ios_base::failbit.</p>

<p>Note that the digit grouping effect for pointers is a bit ambiguous in the standard and shouldn't be relied on. See DR 344.</p>

<p>If parsing the string yields a valid value for <i>v</i>, <i>v</i> is set. Otherwise, sets err to ios_base::failbit and leaves <i>v</i> unaltered. Sets err to ios_base::eofbit if the stream is emptied.</p>

<p><b>Parameters</b></p>
<p><i>__in</i> Start of input stream.
<br/>
<i>__end</i> End of input stream.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after reading.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>locale::id</b> <b>std::num_get</b>&lt; _CharT, _InIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
