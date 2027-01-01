---
title: "std::moneypunct(3)"
name: "std-moneypunct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-moneypunct/"
description: "std::moneypunct< _CharT, _Intl > – Primary class template moneypunct."
---

<p>std::moneypunct&lt; _CharT, _Intl &gt; – Primary class template moneypunct.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet, and std::money_base.</p><p>Inherited by std::moneypunct_byname&lt; _CharT, _Intl &gt;.</p><h3>Public Types</h3><pre><code>enum { _S_minus, _S_zero, _S_end }
typedef __moneypunct_cache&lt; _CharT, _Intl &gt; __cache_type
enum part { none, space, symbol, sign, value }
typedef _CharT char_type
Public typedefs. typedef basic_string&lt; _CharT &gt; string_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>moneypunct (__c_locale __cloc, const char *__s, size_t __refs=0) Internal constructor. Not for general use. moneypunct (__cache_type *__cache, size_t __refs=0) Constructor performs initialization. moneypunct (size_t __refs=0) Constructor performs initialization. string_type curr_symbol () const Return currency symbol string. char_type decimal_point () const Return decimal point character. int frac_digits () const Return number of digits in fraction. string grouping () const Return grouping specification. string_type negative_sign () const Return negative sign string. string_type positive_sign () const Return positive sign string. char_type thousands_sep () const Return thousands separator character.</p><p>pattern pos_format () const Return pattern for money values. pattern neg_format () const Return pattern for money values.</p><h3>Static Public Member Functions</h3><pre><code>static pattern _S_construct_pattern (char __precedes, char __space, char __posn) throw ()</code></pre><h3>Static Public Attributes</h3><p>static const char * _S_atoms static const pattern _S_default_pattern static locale::id id Numpunct facet id. static const bool intl This value is provided by the standard, but no reason for its existence.</p><h3>Protected Member Functions</h3><p>virtual ~moneypunct () Destructor. void _M_initialize_moneypunct (__c_locale __cloc=0, const char *__name=0) void _M_initialize_moneypunct (__c_locale, const char *) void _M_initialize_moneypunct (__c_locale, const char *) void _M_initialize_moneypunct (__c_locale, const char *) void _M_initialize_moneypunct (__c_locale, const char *) virtual string_type do_curr_symbol () const Return currency symbol string. virtual char_type do_decimal_point () const Return decimal point character. virtual int do_frac_digits () const Return number of digits in fraction. virtual string do_grouping () const Return grouping specification. virtual pattern do_neg_format () const Return pattern for money values. virtual string_type do_negative_sign () const Return negative sign string. virtual pattern do_pos_format () const Return pattern for money values. virtual string_type do_positive_sign () const Return positive sign string. virtual char_type do_thousands_sep () const Return thousands separator character.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, bool _Intl&gt;</h3>
<p>class std::moneypunct&lt; _CharT, _Intl &gt;&quot;Primary class template moneypunct.</p>
<p>This facet encapsulates the punctuation, grouping and other formatting features of money amount string representations.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, bool _Intl&gt; typedef _CharT <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; typedef <b>basic_string</b>&lt;_CharT&gt; <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::string_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::moneypunct (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::moneypunct (__cache_type * __cache, size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is an internal constructor.</p>

<p><b>Parameters</b></p>
<p><i>__cache</i> Cache for optimization.
<br/>
<i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::moneypunct (__c_locale __cloc, const char * __s, size_t __refs = 0) [inline], [explicit]</h3>
<p>Internal constructor. Not for general use. This is a constructor for use by the library itself to set up new locales.</p>

<p><b>Parameters</b></p>
<p><i>__cloc</i> The C locale.
<br/>
<i>__s</i> The name of a locale.
<br/>
<i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::~<b>moneypunct</b> () [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::curr_symbol () const [inline]</h3>
<p>Return currency symbol string. This function returns a string_type to use as a currency symbol. It does so by returning returning moneypunct&lt;char_type&gt;::do_curr_symbol().</p>

<p><b>Returns</b></p>
<p><i>string_type</i> representing a currency symbol.</p>
<p>References <b>do_curr_symbol()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>char_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::decimal_point () const [inline]</h3>
<p>Return decimal point character. This function returns a char_type to use as a decimal point. It does so by returning returning moneypunct&lt;char_type&gt;::do_decimal_point().</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a decimal point.</p>
<p>References <b>do_decimal_point()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_curr_symbol () const [inline], [protected], [virtual]</h3>
<p>Return currency symbol string. This function returns a string_type to use as a currency symbol. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>curr_symbol() for details.</p>
<p><b>Returns</b></p>
<p><i>string_type</i> representing a currency symbol.</p>
<p>Referenced by <b>curr_symbol()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>char_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_decimal_point () const [inline], [protected], [virtual]</h3>
<p>Return decimal point character. Returns a char_type to use as a decimal point. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a decimal point.</p>
<p>Referenced by <b>decimal_point()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual int <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_frac_digits () const [inline], [protected], [virtual]</h3>
<p>Return number of digits in fraction. This function returns the exact number of digits that make up the fractional part of a money amount. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>frac_digits() for details.</p>
<p><b>Returns</b></p>
<p>Number of digits in amount fraction.</p>
<p>Referenced by <b>frac_digits()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>string</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_grouping () const [inline], [protected], [virtual]</h3>
<p>Return grouping specification. Returns a string representing groupings for the integer part of a number. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>grouping() for details.</p>
<p><b>Returns</b></p>
<p>String representing grouping specification.</p>
<p>Referenced by <b>grouping()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual pattern <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_neg_format () const [inline], [protected], [virtual]</h3>
<p>Return pattern for money values. This function returns a pattern describing the formatting of a negative valued money amount. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>neg_format() for details.</p>
<p><b>Returns</b></p>
<p>Pattern for money values.</p>
<p>Referenced by <b>neg_format()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_negative_sign () const [inline], [protected], [virtual]</h3>
<p>Return negative sign string. This function returns a string_type to use as a sign for negative amounts. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>negative_sign() for details.</p>
<p><b>Returns</b></p>
<p><i>string_type</i> representing a negative sign.</p>
<p>Referenced by <b>negative_sign()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual pattern <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_pos_format () const [inline], [protected], [virtual]</h3>
<p>Return pattern for money values. This function returns a pattern describing the formatting of a positive valued money amount. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>pos_format() for details.</p>
<p><b>Returns</b></p>
<p>Pattern for money values.</p>
<p>Referenced by <b>pos_format()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_positive_sign () const [inline], [protected], [virtual]</h3>
<p>Return positive sign string. This function returns a string_type to use as a sign for positive amounts. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>positive_sign() for details.</p>
<p><b>Returns</b></p>
<p><i>string_type</i> representing a positive sign.</p>
<p>Referenced by <b>positive_sign()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; virtual <b>char_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::do_thousands_sep () const [inline], [protected], [virtual]</h3>
<p>Return thousands separator character. Returns a char_type to use as a thousands separator. This function is a hook for derived classes to change the value returned.</p>

<p><b>Returns</b></p>
<p><i>char_type</i> representing a thousands separator.</p>
<p>Referenced by <b>thousands_sep()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; int <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::frac_digits () const [inline]</h3>
<p>Return number of digits in fraction. This function returns the exact number of digits that make up the fractional part of a money amount. It does so by returning returning moneypunct&lt;char_type&gt;::do_frac_digits().</p>

<p>The fractional part of a money amount is optional. But if it is present, there must be frac_digits() digits.</p>

<p><b>Returns</b></p>
<p>Number of digits in amount fraction.</p>
<p>References <b>do_frac_digits()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>string</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::grouping () const [inline]</h3>
<p>Return grouping specification. This function returns a string representing groupings for the integer part of an amount. Groupings indicate where thousands separators should be inserted.</p>

<p>Each char in the return string is interpret as an integer rather than a character. These numbers represent the number of digits in a group. The first char in the string represents the number of digits in the least significant group. If a char is negative, it indicates an unlimited number of digits for the group. If more chars from the string are required to group a number, the last char is used repeatedly.</p>

<p>For example, if the grouping() returns \003\002 and is applied to the number 123456789, this corresponds to 12,34,56,789. Note that if the string was 32, this would put more than 50 digits into the least significant group if the character set is ASCII.</p>

<p>The string is returned by calling moneypunct&lt;char_type&gt;::do_grouping().</p>

<p><b>Returns</b></p>
<p>string representing grouping specification.</p>
<p>References <b>do_grouping()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; pattern <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::neg_format () const [inline]</h3>
<p>Return pattern for money values. This function returns a pattern describing the formatting of a positive or negative valued money amount. It does so by returning returning moneypunct&lt;char_type&gt;::do_pos_format() or moneypunct&lt;char_type&gt;::do_neg_format().</p>

<p>The pattern has 4 fields describing the ordering of symbol, sign, value, and none or space. There must be one of each in the pattern. The none and space enums may not appear in the first field and space may not appear in the final field.</p>

<p>The parts of a money string must appear in the order indicated by the fields of the pattern. The symbol field indicates that the value of curr_symbol() may be present. The sign field indicates that the value of positive_sign() or negative_sign() must be present. The value field indicates that the absolute value of the money amount is present. none indicates 0 or more whitespace characters, except at the end, where it permits no whitespace. space indicates that 1 or more whitespace characters must be present.</p>

<p>For example, for the US locale and pos_format() pattern {symbol,sign,value,none}, curr_symbol() == '$' positive_sign() == '+', and value 10.01, and options set to force the symbol, the corresponding string is $+10.01.</p>

<p><b>Returns</b></p>
<p>Pattern for money values.</p>
<p>References <b>do_neg_format()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::negative_sign () const [inline]</h3>
<p>Return negative sign string. This function returns a string_type to use as a sign for negative amounts. It does so by returning returning moneypunct&lt;char_type&gt;::do_negative_sign().</p>

<p>If the return value contains more than one character, the first character appears in the position indicated by neg_format() and the remainder appear at the end of the formatted string.</p>

<p><b>Returns</b></p>
<p><i>string_type</i> representing a negative sign.</p>
<p>References <b>do_negative_sign()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; pattern <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::pos_format () const [inline]</h3>
<p>Return pattern for money values. This function returns a pattern describing the formatting of a positive or negative valued money amount. It does so by returning returning moneypunct&lt;char_type&gt;::do_pos_format() or moneypunct&lt;char_type&gt;::do_neg_format().</p>

<p>The pattern has 4 fields describing the ordering of symbol, sign, value, and none or space. There must be one of each in the pattern. The none and space enums may not appear in the first field and space may not appear in the final field.</p>

<p>The parts of a money string must appear in the order indicated by the fields of the pattern. The symbol field indicates that the value of curr_symbol() may be present. The sign field indicates that the value of positive_sign() or negative_sign() must be present. The value field indicates that the absolute value of the money amount is present. none indicates 0 or more whitespace characters, except at the end, where it permits no whitespace. space indicates that 1 or more whitespace characters must be present.</p>

<p>For example, for the US locale and pos_format() pattern {symbol,sign,value,none}, curr_symbol() == '$' positive_sign() == '+', and value 10.01, and options set to force the symbol, the corresponding string is $+10.01.</p>

<p><b>Returns</b></p>
<p>Pattern for money values.</p>
<p>References <b>do_pos_format()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>string_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::positive_sign () const [inline]</h3>
<p>Return positive sign string. This function returns a string_type to use as a sign for positive amounts. It does so by returning returning moneypunct&lt;char_type&gt;::do_positive_sign().</p>

<p>If the return value contains more than one character, the first character appears in the position indicated by pos_format() and the remainder appear at the end of the formatted string.</p>

<p><b>Returns</b></p>
<p><i>string_type</i> representing a positive sign.</p>
<p>References <b>do_positive_sign()</b>.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>char_type</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::thousands_sep () const [inline]</h3>
<p>Return thousands separator character. This function returns a char_type to use as a thousands separator. It does so by returning returning moneypunct&lt;char_type&gt;::do_thousands_sep().</p>

<p><b>Returns</b></p>
<p>char_type representing a thousands separator.</p>
<p>References <b>do_thousands_sep()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, bool _Intl&gt; <b>locale::id</b> <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::id [static]</h3>
<p>Numpunct facet id.</p> <h3>template&lt;typename _CharT, bool _Intl&gt; const bool <b>std::moneypunct</b>&lt; _CharT, _Intl &gt;::intl [static]</h3>
<p>This value is provided by the standard, but no reason for its existence.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
