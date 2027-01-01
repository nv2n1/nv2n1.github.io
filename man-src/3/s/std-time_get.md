---
title: "std::time_get(3)"
name: "std-time_get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-time_get/"
description: "std::time_get< _CharT, _InIter > – Primary class template time_get."
---

<p>std::time_get&lt; _CharT, _InIter &gt; – Primary class template time_get.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet, and std::time_base.</p><p>Inherited by std::time_get_byname&lt; _CharT, _InIter &gt;.</p><h3>Public Types</h3><p>enum dateorder { no_order, dmy, mdy, ymd, ydm }</p><pre><code>typedef _CharT char_type
Public typedefs. typedef _InIter iter_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>time_get (size_t __refs=0) Constructor performs initialization. dateorder date_order () const Return preferred order of month, day, and year. iter_type get (iter_type __s, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm, char __format, char __modifier=0) const Parse input string according to format. iter_type get (iter_type __s, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm, const char_type *__fmt, const char_type *__fmtend) const Parse input string according to format. iter_type get_date (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input date string. iter_type get_monthname (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input month string. iter_type get_time (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input time string. iter_type get_weekday (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input weekday string. iter_type get_year (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input year string.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~time_get () Destructor. iter_type _M_extract_name (iter_type __beg, iter_type __end, int &amp;__member, const _CharT **__names, size_t __indexlen, ios_base &amp;__io, ios_base::iostate &amp;__err) const iter_type _M_extract_num (iter_type __beg, iter_type __end, int &amp;__member, int __min, int __max, size_t __len, ios_base &amp;__io, ios_base::iostate &amp;__err) const iter_type _M_extract_via_format (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm, const _CharT *__format) const iter_type _M_extract_wday_or_month (iter_type __beg, iter_type __end, int &amp;__member, const _CharT **__names, size_t __indexlen, ios_base &amp;__io, ios_base::iostate &amp;__err) const virtual dateorder do_date_order () const Return preferred order of month, day, and year. iter_type do_get (iter_type __s, iter_type __end, ios_base &amp;__f, ios_base::iostate &amp;__err, tm *__tm, char __format, char __modifier) const Parse input string according to format. virtual iter_type do_get_date (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input date string. virtual iter_type do_get_monthname (iter_type __beg, iter_type __end, ios_base &amp;, ios_base::iostate &amp;__err, tm *__tm) const Parse input month string. virtual iter_type do_get_time (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input time string. virtual iter_type do_get_weekday (iter_type __beg, iter_type __end, ios_base &amp;, ios_base::iostate &amp;__err, tm *__tm) const Parse input weekday string. virtual iter_type do_get_year (iter_type __beg, iter_type __end, ios_base &amp;__io, ios_base::iostate &amp;__err, tm *__tm) const Parse input year string.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _InIter&gt;</h3>
<p>class std::time_get&lt; _CharT, _InIter &gt;&quot;Primary class template time_get.</p>
<p>This facet encapsulates the code to parse and return a date or time from a string. It is used by the istream numeric extraction operators.</p>

<p>The time_get template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the time_get facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _CharT <b>std::time_get</b>&lt; _CharT, _InIter &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; typedef _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::iter_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>std::time_get</b>&lt; _CharT, _InIter &gt;::time_get (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; virtual <b>std::time_get</b>&lt; _CharT, _InIter &gt;::~<b>time_get</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; dateorder <b>std::time_get</b>&lt; _CharT, _InIter &gt;::date_order () const [inline]</h3>
<p>Return preferred order of month, day, and year. This function returns an enum from time_base::dateorder giving the preferred ordering if the format <i>x</i> given to time_put::put() only uses month, day, and year. If the format <i>x</i> for the associated locale uses other fields, this function returns time_base::dateorder::noorder.</p>

<p>NOTE: The library always returns noorder at the moment.</p>

<p><b>Returns</b></p>
<p>A member of time_base::dateorder.</p>
<p>References <b>do_date_order()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _GLIBCXX_END_NAMESPACE_LDBL_OR_CXX11 time_base::dateorder <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_date_order () const [protected], [virtual]</h3>
<p>Return preferred order of month, day, and year. This function returns an enum from time_base::dateorder giving the preferred ordering if the format <i>x</i> given to time_put::put() only uses month, day, and year. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p>A member of time_base::dateorder.</p>
<p>Referenced by <b>date_order()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get (<b>iter_type</b> __s, <b>iter_type</b> __end, <b>ios_base</b> &amp; __f, <b>ios_base::iostate</b> &amp; __err, tm * __tm, char __format, char __modifier) const [inline], [protected]</h3>
<p>Parse input string according to format. This function parses the string according to the provided format and optional modifier. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get() for more details.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__f</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.
<br/>
<i>__format</i> Format specifier.
<br/>
<i>__modifier</i> Format modifier.</p>
<p><b>Returns</b></p>
<p>Iterator to first char not parsed.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::goodbit</b>, <b>std::use_facet()</b>, and <b>std::__ctype_abstract_base&lt; _CharT &gt;::widen()</b>.</p>
<p>Referenced by <b>get()</b>, and <b>get()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get_date (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [protected], [virtual]</h3>
<p>Parse input date string. This function parses a date according to the format <i>X</i> and puts the results into a user-supplied struct tm. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get_date() for details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond date string.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::eofbit</b>, and <b>std::use_facet()</b>.</p>
<p>Referenced by <b>get_date()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get_monthname (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [protected], [virtual]</h3>
<p>Parse input month string. This function parses a month name and puts the results into a user-supplied struct tm. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get_monthname() for details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond month name.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, and <b>std::use_facet()</b>.</p>
<p>Referenced by <b>get_monthname()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get_time (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [protected], [virtual]</h3>
<p>Parse input time string. This function parses a time according to the format <i>x</i> and puts the results into a user-supplied struct tm. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get_time() for details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond time string.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::eofbit</b>, and <b>std::use_facet()</b>.</p>
<p>Referenced by <b>get_time()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get_weekday (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [protected], [virtual]</h3>
<p>Parse input weekday string. This function parses a weekday name and puts the results into a user-supplied struct tm. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get_weekday() for details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond weekday name.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, and <b>std::use_facet()</b>.</p>
<p>Referenced by <b>get_weekday()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::do_get_year (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [protected], [virtual]</h3>
<p>Parse input year string. This function reads up to 4 characters to parse a year string and puts the results into a user-supplied struct tm. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>get_year() for details.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond year.</p>
<p>References <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, and <b>std::ios_base::goodbit</b>.</p>
<p>Referenced by <b>get_year()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __s, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm, char __format, char __modifier = 0) const [inline]</h3>
<p>Parse input string according to format. This function calls time_get::do_get with the provided parameters.</p>
<p><b>See also</b></p>
<p>do_get() and get().</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.
<br/>
<i>__format</i> Format specifier.
<br/>
<i>__modifier</i> Format modifier.</p>
<p><b>Returns</b></p>
<p>Iterator to first char not parsed.</p>
<p>References <b>do_get()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; _InIter <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get (<b>iter_type</b> __s, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm, const <b>char_type</b> * __fmt, const <b>char_type</b> * __fmtend) const [inline]</h3>
<p>Parse input string according to format. This function parses the input string according to a provided format string. It does the inverse of time_put::put. The format string follows the format specified for <a href="/docs/linux/man/3-strftime/">strftime</a>(3)/strptime(3). The actual parsing is done by time_get::do_get.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.
<br/>
<i>__fmt</i> Start of the format string.
<br/>
<i>__fmtend</i> End of the format string.</p>
<p><b>Returns</b></p>
<p>Iterator to first char not parsed.</p>
<p>References <b>std::ios_base::_M_getloc()</b>, <b>do_get()</b>, <b>std::ios_base::eofbit</b>, <b>std::ios_base::failbit</b>, <b>std::ios_base::goodbit</b>, <b>std::__ctype_abstract_base&lt; _CharT &gt;::is()</b>, <b>std::__ctype_abstract_base&lt; _CharT &gt;::narrow()</b>, <b>std::__ctype_abstract_base&lt; _CharT &gt;::tolower()</b>, <b>std::__ctype_abstract_base&lt; _CharT &gt;::toupper()</b>, and <b>std::use_facet()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get_date (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [inline]</h3>
<p>Parse input date string. This function parses a date according to the format <i>x</i> and puts the results into a user-supplied struct tm. The result is returned by calling time_get::do_get_date().</p>

<p>If there is a valid date string according to format <i>x</i>, <i>tm</i> will be filled in accordingly and the returned iterator will point to the first character beyond the date string. If an error occurs before the end, err |= ios_base::failbit. If parsing reads all the characters, err |= ios_base::eofbit.</p>

<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond date string.</p>
<p>References <b>do_get_date()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get_monthname (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [inline]</h3>
<p>Parse input month string. This function parses a month name and puts the results into a user-supplied struct tm. The result is returned by calling time_get::do_get_monthname().</p>

<p>Parsing starts by parsing an abbreviated month name. If a valid abbreviation is followed by a character that would lead to the full month name, parsing continues until the full name is found or an error occurs. Otherwise parsing finishes at the end of the abbreviated name.</p>

<p>If an error occurs before the end, err |= ios_base::failbit. If parsing reads all the characters, err |= ios_base::eofbit.</p>

<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond month name.</p>
<p>References <b>do_get_monthname()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get_time (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [inline]</h3>
<p>Parse input time string. This function parses a time according to the format <i>X</i> and puts the results into a user-supplied struct tm. The result is returned by calling time_get::do_get_time().</p>

<p>If there is a valid time string according to format <i>X</i>, <i>tm</i> will be filled in accordingly and the returned iterator will point to the first character beyond the time string. If an error occurs before the end, err |= ios_base::failbit. If parsing reads all the characters, err |= ios_base::eofbit.</p>

<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond time string.</p>
<p>References <b>do_get_time()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get_weekday (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [inline]</h3>
<p>Parse input weekday string. This function parses a weekday name and puts the results into a user-supplied struct tm. The result is returned by calling time_get::do_get_weekday().</p>

<p>Parsing starts by parsing an abbreviated weekday name. If a valid abbreviation is followed by a character that would lead to the full weekday name, parsing continues until the full name is found or an error occurs. Otherwise parsing finishes at the end of the abbreviated name.</p>

<p>If an error occurs before the end, err |= ios_base::failbit. If parsing reads all the characters, err |= ios_base::eofbit.</p>

<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond weekday name.</p>
<p>References <b>do_get_weekday()</b>.</p> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>iter_type</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::get_year (<b>iter_type</b> __beg, <b>iter_type</b> __end, <b>ios_base</b> &amp; __io, <b>ios_base::iostate</b> &amp; __err, tm * __tm) const [inline]</h3>
<p>Parse input year string. This function reads up to 4 characters to parse a year string and puts the results into a user-supplied struct tm. The result is returned by calling time_get::do_get_year().</p>

<p>4 consecutive digits are interpreted as a full year. If there are exactly 2 consecutive digits, the library interprets this as the number of years since 1900.</p>

<p>If an error occurs before the end, err |= ios_base::failbit. If parsing reads all the characters, err |= ios_base::eofbit.</p>

<p><b>Parameters</b></p>
<p><i>__beg</i> Start of string to parse.
<br/>
<i>__end</i> End of string to parse.
<br/>
<i>__io</i> Source of the locale.
<br/>
<i>__err</i> Error flags to set.
<br/>
<i>__tm</i> Pointer to struct tm to fill in.</p>
<p><b>Returns</b></p>
<p>Iterator to first char beyond year.</p>
<p>References <b>do_get_year()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _InIter&gt; <b>locale::id</b> <b>std::time_get</b>&lt; _CharT, _InIter &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
