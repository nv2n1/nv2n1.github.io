---
title: "std::numpunct_byname(3)"
name: "std-numpunct_byname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-numpunct_byname/"
description: "std::numpunct_byname< _CharT > – class numpunct_byname [22.2.3.2]."
---

<p>std::numpunct_byname&lt; _CharT &gt; – class numpunct_byname [22.2.3.2].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets.h&gt;</code></pre><p>Inherits std::numpunct&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef __numpunct_cache&lt; _CharT &gt; __cache_type
typedef _CharT char_type
typedef basic_string&lt; _CharT &gt; string_type</code></pre><h3>Public Member Functions</h3><p>numpunct_byname (const char *__s, size_t __refs=0) numpunct_byname (const string &amp;__s, size_t __refs=0) char_type decimal_point () const Return decimal point character. string_type falsename () const Return string representation of bool false. string grouping () const Return grouping specification. char_type thousands_sep () const Return thousands separator character. string_type truename () const Return string representation of bool true.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>void _M_initialize_numpunct (__c_locale __cloc) void _M_initialize_numpunct (__c_locale __cloc) void _M_initialize_numpunct (__c_locale __cloc=0) virtual char_type do_decimal_point () const Return decimal point character. virtual string_type do_falsename () const Return string representation of bool false. virtual string do_grouping () const Return grouping specification. virtual char_type do_thousands_sep () const Return thousands separator character. virtual string_type do_truename () const Return string representation of bool true.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Protected Attributes</h3><p>__cache_type * _M_data</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::numpunct_byname&lt; _CharT &gt;&quot;class numpunct_byname [22.2.3.2].</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT&gt; char_type <b>std::numpunct</b>&lt; _CharT &gt;::decimal_point () const [inline], [inherited]</h3>
<p>Return decimal point character. This function returns a char_type to use as a decimal point. It does so by returning returning numpunct&lt;char_type&gt;::do_decimal_point().</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a decimal point.</p>
<p>References <b>do_decimal_point()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual char_type <b>std::numpunct</b>&lt; _CharT &gt;::do_decimal_point () const [inline], [protected], [virtual], [inherited]</h3>
<p>Return decimal point character. Returns a char_type to use as a decimal point. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a decimal point.</p>
<p>Referenced by <b>decimal_point()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual string_type <b>std::numpunct</b>&lt; _CharT &gt;::do_falsename () const [inline], [protected], [virtual], [inherited]</h3>
<p>Return string representation of bool false. Returns a string_type containing the text representation for false bool variables. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p>string_type representing printed form of false.</p>
<p>Referenced by <b>falsename()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual <b>string</b> <b>std::numpunct</b>&lt; _CharT &gt;::do_grouping () const [inline], [protected], [virtual], [inherited]</h3>
<p>Return grouping specification. Returns a string representing groupings for the integer part of a number. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>grouping() for details.</p>
<p><b>Returns</b></p>
<p>String representing grouping specification.</p>
<p>Referenced by <b>grouping()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual char_type <b>std::numpunct</b>&lt; _CharT &gt;::do_thousands_sep () const [inline], [protected], [virtual], [inherited]</h3>
<p>Return thousands separator character. Returns a char_type to use as a thousands separator. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a thousands separator.</p>
<p>Referenced by <b>thousands_sep()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual string_type <b>std::numpunct</b>&lt; _CharT &gt;::do_truename () const [inline], [protected], [virtual], [inherited]</h3>
<p>Return string representation of bool true. Returns a string_type containing the text representation for true bool variables. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p>string_type representing printed form of true.</p>
<p>Referenced by <b>truename()</b>.</p> <h3>template&lt;typename _CharT&gt; string_type <b>std::numpunct</b>&lt; _CharT &gt;::falsename () const [inline], [inherited]</h3>
<p>Return string representation of bool false. This function returns a string_type containing the text representation for false bool variables. It does so by calling numpunct&lt;char_type&gt;::do_falsename().</p>

<p><b>Returns</b></p>
<p>string_type representing printed form of false.</p>
<p>References <b>do_falsename()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>string</b> <b>std::numpunct</b>&lt; _CharT &gt;::grouping () const [inline], [inherited]</h3>
<p>Return grouping specification. This function returns a string representing groupings for the integer part of a number. Groupings indicate where thousands separators should be inserted in the integer part of a number.</p>

<p>Each char in the return string is interpret as an integer rather than a character. These numbers represent the number of digits in a group. The first char in the string represents the number of digits in the least significant group. If a char is negative, it indicates an unlimited number of digits for the group. If more chars from the string are required to group a number, the last char is used repeatedly.</p>

<p>For example, if the grouping() returns &quot;\003\002&quot; and is applied to the number 123456789, this corresponds to 12,34,56,789. Note that if the string was &quot;32&quot;, this would put more than 50 digits into the least significant group if the character set is ASCII.</p>

<p>The string is returned by calling numpunct&lt;char_type&gt;::do_grouping().</p>

<p><b>Returns</b></p>
<p>string representing grouping specification.</p>
<p>References <b>do_grouping()</b>.</p> <h3>template&lt;typename _CharT&gt; char_type <b>std::numpunct</b>&lt; _CharT &gt;::thousands_sep () const [inline], [inherited]</h3>
<p>Return thousands separator character. This function returns a char_type to use as a thousands separator. It does so by returning returning numpunct&lt;char_type&gt;::do_thousands_sep().</p>

<p><b>Returns</b></p>
<p>char_type representing a thousands separator.</p>
<p>References <b>do_thousands_sep()</b>.</p> <h3>template&lt;typename _CharT&gt; string_type <b>std::numpunct</b>&lt; _CharT &gt;::truename () const [inline], [inherited]</h3>
<p>Return string representation of bool true. This function returns a string_type containing the text representation for true bool variables. It does so by calling numpunct&lt;char_type&gt;::do_truename().</p>

<p><b>Returns</b></p>
<p>string_type representing printed form of true.</p>
<p>References <b>do_truename()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>locale::id</b> <b>std::numpunct</b>&lt; _CharT &gt;::id [static], [inherited]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
