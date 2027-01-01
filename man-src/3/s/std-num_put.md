---
title: "std::num_put(3)"
name: "std-num_put"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-num_put/"
description: "std::num_put< _CharT, _OutIter > – Primary class template num_put."
---

<p>std::num_put&lt; _CharT, _OutIter &gt; – Primary class template num_put.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets.h&gt;</code></pre><p>Inherits std::locale::facet.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef _OutIter iter_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>num_put (size_t __refs=0) Constructor performs initialization. template&lt;typename _ValueT&gt; _OutIter _M_insert_float (_OutIter __s, ios_base &amp;__io, _CharT __fill, char __mod, _ValueT __v) const template&lt;typename _ValueT&gt; _OutIter _M_insert_int (_OutIter __s, ios_base &amp;__io, _CharT __fill, _ValueT __v) const iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, bool __v) const Numeric formatting. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, const void *__v) const Numeric formatting.</p><p>iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, long __v) const Numeric formatting. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, unsigned long __v) const Numeric formatting. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, long long __v) const Numeric formatting. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, unsigned long long __v) const Numeric formatting.</p><p>iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, double __v) const Numeric formatting. iter_type put (iter_type __s, ios_base &amp;__io, char_type __fill, long double __v) const Numeric formatting.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~num_put () Destructor. void _M_group_float (const char *__grouping, size_t __grouping_size, char_type __sep, const char_type *__p, char_type *__new, char_type *__cs, int &amp;__len) const void _M_group_int (const char *__grouping, size_t __grouping_size, char_type __sep, ios_base &amp;__io, char_type *__new, char_type *__cs, int &amp;__len) const template&lt;typename _ValueT&gt; iter_type _M_insert_float (iter_type, ios_base &amp;__io, char_type __fill, char __mod, _ValueT __v) const template&lt;typename _ValueT&gt; iter_type _M_insert_int (iter_type, ios_base &amp;__io, char_type __fill, _ValueT __v) const void _M_pad (char_type __fill, streamsize __w, ios_base &amp;__io, char_type *__new, const char_type *__cs, int &amp;__len) const</p><p>virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, bool __v) const Numeric formatting. virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, long __v) const Numeric formatting. virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, unsigned long __v) const Numeric formatting. virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, long long __v) const Numeric formatting. virtual iter_type do_put (iter_type __s, ios_base &amp;__io, char_type __fill, unsigned long long __v) const Numeric formatting. virtual iter_type do_put (iter_type, ios_base &amp;, char_type, double) const Numeric formatting. virtual iter_type do_put (iter_type, ios_base &amp;, char_type, long double) const Numeric formatting. virtual iter_type do_put (iter_type, ios_base &amp;, char_type, const void *) const Numeric formatting.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt;</h3>
<p>class std::num_put&lt; _CharT, _OutIter &gt;&quot;Primary class template num_put.</p>
<p>This facet encapsulates the code to convert a number to a string. It is used by the ostream numeric insertion operators.</p>

<p>The num_put template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the num_put facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _CharT <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; typedef _OutIter <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::num_put (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::~<b>num_put</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, bool __v) const [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::adjustfield</b>, <b>std::ios_base::boolalpha</b>, <b>std::ios_base::flags()</b>, <b>std::ios_base::left</b>, and <b>std::ios_base::width()</b>.</p>
<p>Referenced by <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>, and <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::put()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long __v) const [inline], [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long long __v) const [inline], [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, unsigned long __v) const [inline], [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; virtual <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, unsigned long long __v) const [inline], [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const void * __v) const [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>References <b>std::ios_base::basefield</b>, <b>std::ios_base::flags()</b>, <b>std::ios_base::hex</b>, <b>std::ios_base::showbase</b>, and <b>std::ios_base::uppercase</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, double __v) const [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; _OutIter <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::do_put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long double __v) const [protected], [virtual]</h3>
<p>Numeric formatting. These functions do the work of formatting numeric values and inserting them into a stream. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, bool __v) const [inline]</h3>
<p>Numeric formatting. Formats the boolean <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>If ios_base::boolalpha is set, writes ctype&lt;CharT&gt;::truename() or ctype&lt;CharT&gt;::falsename(). Otherwise formats <i>v</i> as an int.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, const void * __v) const [inline]</h3>
<p>Numeric formatting. Formats the pointer value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>This function formats <i>v</i> as an unsigned long with ios_base::hex and ios_base::showbase set.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, double __v) const [inline]</h3>
<p>Numeric formatting. Formats the floating point value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::floatfield. If equal to ios_base::fixed, formats like the printf f specifier. Else if equal to ios_base::scientific, formats like e or E with ios_base::uppercase unset or set respectively. Otherwise, formats like g or G depending on uppercase. Note that if both fixed and scientific are set, the effect will also be like g or G.</p>

<p>The output precision is given by io.precision(). This precision is capped at numeric_limits::digits10 + 2 (different for double and long double). The default precision is 6.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showpoint is set, a decimal point will always be output.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long __v) const [inline]</h3>
<p>Numeric formatting. Formats the integral value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, formats like the printf o specifier. Else if equal to ios_base::hex, formats like x or X with ios_base::uppercase unset or set respectively. Otherwise, formats like d, ld, lld for signed and u, lu, llu for unsigned values. Note that if both oct and hex are set, neither will take effect.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showbase is set, '0' precedes octal values (except 0) and '0[xX]' precedes hex values.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long double __v) const [inline]</h3>
<p>Numeric formatting. Formats the floating point value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::floatfield. If equal to ios_base::fixed, formats like the printf f specifier. Else if equal to ios_base::scientific, formats like e or E with ios_base::uppercase unset or set respectively. Otherwise, formats like g or G depending on uppercase. Note that if both fixed and scientific are set, the effect will also be like g or G.</p>

<p>The output precision is given by io.precision(). This precision is capped at numeric_limits::digits10 + 2 (different for double and long double). The default precision is 6.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showpoint is set, a decimal point will always be output.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, long long __v) const [inline]</h3>
<p>Numeric formatting. Formats the integral value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, formats like the printf o specifier. Else if equal to ios_base::hex, formats like x or X with ios_base::uppercase unset or set respectively. Otherwise, formats like d, ld, lld for signed and u, lu, llu for unsigned values. Note that if both oct and hex are set, neither will take effect.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showbase is set, '0' precedes octal values (except 0) and '0[xX]' precedes hex values.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, unsigned long __v) const [inline]</h3>
<p>Numeric formatting. Formats the integral value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, formats like the printf o specifier. Else if equal to ios_base::hex, formats like x or X with ios_base::uppercase unset or set respectively. Otherwise, formats like d, ld, lld for signed and u, lu, llu for unsigned values. Note that if both oct and hex are set, neither will take effect.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showbase is set, '0' precedes octal values (except 0) and '0[xX]' precedes hex values.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>iter_type</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::put (<b>iter_type</b> __s, <b>ios_base</b> &amp; __io, <b>char_type</b> __fill, unsigned long long __v) const [inline]</h3>
<p>Numeric formatting. Formats the integral value <i>v</i> and inserts it into a stream. It does so by calling num_put::do_put().</p>

<p>Formatting is affected by the flag settings in <i>io</i>.</p>

<p>The basic format is affected by the value of io.flags() &amp; ios_base::basefield. If equal to ios_base::oct, formats like the printf o specifier. Else if equal to ios_base::hex, formats like x or X with ios_base::uppercase unset or set respectively. Otherwise, formats like d, ld, lld for signed and u, lu, llu for unsigned values. Note that if both oct and hex are set, neither will take effect.</p>

<p>If ios_base::showpos is set, '+' is output before positive values. If ios_base::showbase is set, '0' precedes octal values (except 0) and '0[xX]' precedes hex values.</p>

<p>The decimal point character used is numpunct::decimal_point(). Thousands separators are inserted according to numpunct::grouping() and numpunct::thousands_sep().</p>

<p>If io.width() is non-zero, enough <i>fill</i> characters are inserted to make the result at least that wide. If (io.flags() &amp; ios_base::adjustfield) == ios_base::left, result is padded at the end. If ios_base::internal, then padding occurs immediately after either a '+' or '-' or after '0x' or '0X'. Otherwise, padding occurs at the beginning.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Stream to write to.
<br/>
<i>__io</i> Source of locale and flags.
<br/>
<i>__fill</i> Char_type to use for filling.
<br/>
<i>__v</i> Value to format and insert.</p>
<p><b>Returns</b></p>
<p>Iterator after writing.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _OutIter&gt; <b>locale::id</b> <b>std::num_put</b>&lt; _CharT, _OutIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
