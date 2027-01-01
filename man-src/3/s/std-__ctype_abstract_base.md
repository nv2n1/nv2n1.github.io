---
title: "std::__ctype_abstract_base(3)"
name: "std-__ctype_abstract_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__ctype_abstract_base/"
description: "std::__ctype_abstract_base< _CharT > – Common base for ctype facet."
---

<p>std::__ctype_abstract_base&lt; _CharT &gt; – Common base for ctype facet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets.h&gt;</code></pre><p>Inherits std::locale::facet, and std::ctype_base.</p><p>Inherited by std::mask&lt; _CharT &gt;, std::ctype&lt; char &gt;, and std::ctype&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef const int * __to_type
typedef _CharT char_type
Typedef for the template parameter. typedef unsigned short mask</code></pre><h3>Public Member Functions</h3><p>const char_type * is (const char_type *__lo, const char_type *__hi, mask *__vec) const Return a mask array. bool is (mask __m, char_type __c) const Test char_type classification. char narrow (char_type __c, char __dfault) const Narrow char_type to char. const char_type * narrow (const char_type *__lo, const char_type *__hi, char __dfault, char *__to) const Narrow array to char array. const char_type * scan_is (mask __m, const char_type *__lo, const char_type *__hi) const Find char_type matching a mask. const char_type * scan_not (mask __m, const char_type *__lo, const char_type *__hi) const Find char_type not matching a mask. const char_type * tolower (char_type *__lo, const char_type *__hi) const Convert array to lowercase. char_type tolower (char_type __c) const Convert to lowercase. const char_type * toupper (char_type *__lo, const char_type *__hi) const Convert array to uppercase. char_type toupper (char_type __c) const Convert to uppercase. char_type widen (char __c) const Widen char to char_type. const char * widen (const char *__lo, const char *__hi, char_type *__to) const Widen array to char_type.</p><h3>Static Public Attributes</h3><p>static const mask alnum static const mask alpha static const mask blank static const mask cntrl static const mask digit static const mask graph static const mask lower static const mask print static const mask punct static const mask space static const mask upper static const mask xdigit</p><h3>Protected Member Functions</h3><p>__ctype_abstract_base (size_t __refs=0) virtual const char_type * do_is (const char_type *__lo, const char_type *__hi, mask *__vec) const =0 Return a mask array. virtual bool do_is (mask __m, char_type __c) const =0 Test char_type classification. virtual char do_narrow (char_type __c, char __dfault) const =0 Narrow char_type to char. virtual const char_type * do_narrow (const char_type *__lo, const char_type *__hi, char __dfault, char *__to) const =0 Narrow char_type array to char. virtual const char_type * do_scan_is (mask __m, const char_type *__lo, const char_type *__hi) const =0 Find char_type matching mask. virtual const char_type * do_scan_not (mask __m, const char_type *__lo, const char_type *__hi) const =0 Find char_type not matching mask. virtual const char_type * do_tolower (char_type *__lo, const char_type *__hi) const =0 Convert array to lowercase. virtual char_type do_tolower (char_type __c) const =0 Convert to lowercase. virtual const char_type * do_toupper (char_type *__lo, const char_type *__hi) const =0 Convert array to uppercase. virtual char_type do_toupper (char_type __c) const =0 Convert to uppercase. virtual char_type do_widen (char __c) const =0 Widen char. virtual const char * do_widen (const char *__lo, const char *__hi, char_type *__to) const =0 Widen char array.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::__ctype_abstract_base&lt; _CharT &gt;&quot;Common base for ctype facet.</p>
<p>This template class provides implementations of the public functions that forward to the protected virtual functions.</p>

<p>This template also provides abstract stubs for the protected virtual functions.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT&gt; typedef _CharT <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::char_type</h3>
<p>Typedef for the template parameter.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_is (const <b>char_type</b> * __lo, const <b>char_type</b> * __hi, mask * __vec) const [protected], [pure virtual]</h3>
<p>Return a mask array. This function finds the mask for each char_type in the range [lo,hi) and successively writes it to vec. vec must have as many elements as the input.</p>

<p>do_is() is a hook for a derived facet to change the behavior of classifying. do_is() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__vec</i> Pointer to an array of mask storage.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p> <h3>template&lt;typename _CharT&gt; virtual bool <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_is (mask __m, <b>char_type</b> __c) const [protected], [pure virtual]</h3>
<p>Test char_type classification. This function finds a mask M for <i>c</i> and compares it to mask <i>m</i>.</p>

<p>do_is() is a hook for a derived facet to change the behavior of classifying. do_is() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to find the mask of.
<br/>
<i>__m</i> The mask to compare against.</p>
<p><b>Returns</b></p>
<p>(M &amp; __m) != 0.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::is()</b>, and <b>std::mask&lt; _CharT &gt;::is()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual char <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_narrow (<b>char_type</b> __c, char __dfault) const [protected], [pure virtual]</h3>
<p>Narrow char_type to char. This virtual function converts the argument to char using the simplest reasonable transformation. If the conversion fails, dfault is returned instead.</p>

<p>do_narrow() is a hook for a derived facet to change the behavior of narrowing. do_narrow() must always return the same result for the same input.</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.
<br/>
<i>__dfault</i> Char to return if conversion fails.</p>
<p><b>Returns</b></p>
<p>The converted char.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::narrow()</b>, and <b>std::mask&lt; _CharT &gt;::narrow()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_narrow (const <b>char_type</b> * __lo, const <b>char_type</b> * __hi, char __dfault, char * __to) const [protected], [pure virtual]</h3>
<p>Narrow char_type array to char. This virtual function converts each char_type in the range [__lo,__hi) to char using the simplest reasonable transformation and writes the results to the destination array. For any element in the input that cannot be converted, <i>__dfault</i> is used instead.</p>

<p>do_narrow() is a hook for a derived facet to change the behavior of narrowing. do_narrow() must always return the same result for the same input.</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__dfault</i> Char to use if conversion fails.
<br/>
<i>__to</i> Pointer to the destination array.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_scan_is (mask __m, const <b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [protected], [pure virtual]</h3>
<p>Find char_type matching mask. This function searches for and returns the first char_type c in [__lo,__hi) for which is(__m,c) is true.</p>

<p>do_scan_is() is a hook for a derived facet to change the behavior of match searching. do_is() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__m</i> The mask to compare against.
<br/>
<i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p>Pointer to a matching char_type if found, else <i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::scan_is()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_scan_not (mask __m, const <b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [protected], [pure virtual]</h3>
<p>Find char_type not matching mask. This function searches for and returns a pointer to the first char_type c of [lo,hi) for which is(m,c) is false.</p>

<p>do_scan_is() is a hook for a derived facet to change the behavior of match searching. do_is() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__m</i> The mask to compare against.
<br/>
<i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p>Pointer to a non-matching char_type if found, else <i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::scan_not()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_tolower (<b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [protected], [pure virtual]</h3>
<p>Convert array to lowercase. This virtual function converts each char_type in the range [__lo,__hi) to lowercase if possible. Other elements remain untouched.</p>

<p>do_tolower() is a hook for a derived facet to change the behavior of lowercasing. do_tolower() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p> <h3>template&lt;typename _CharT&gt; virtual <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_tolower (<b>char_type</b> __c) const [protected], [pure virtual]</h3>
<p>Convert to lowercase. This virtual function converts the argument to lowercase if possible. If not possible (for example, '2'), returns the argument.</p>

<p>do_tolower() is a hook for a derived facet to change the behavior of lowercasing. do_tolower() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.</p>
<p><b>Returns</b></p>
<p>The lowercase char_type if convertible, else <i>__c</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::tolower()</b>, and <b>std::mask&lt; _CharT &gt;::tolower()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_toupper (<b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [protected], [pure virtual]</h3>
<p>Convert array to uppercase. This virtual function converts each char_type in the range [__lo,__hi) to uppercase if possible. Other elements remain untouched.</p>

<p>do_toupper() is a hook for a derived facet to change the behavior of uppercasing. do_toupper() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p> <h3>template&lt;typename _CharT&gt; virtual <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_toupper (<b>char_type</b> __c) const [protected], [pure virtual]</h3>
<p>Convert to uppercase. This virtual function converts the char_type argument to uppercase if possible. If not possible (for example, '2'), returns the argument.</p>

<p>do_toupper() is a hook for a derived facet to change the behavior of uppercasing. do_toupper() must always return the same result for the same input.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.</p>
<p><b>Returns</b></p>
<p>The uppercase char_type if convertible, else <i>__c</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::toupper()</b>, and <b>std::mask&lt; _CharT &gt;::toupper()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_widen (char __c) const [protected], [pure virtual]</h3>
<p>Widen char. This virtual function converts the char to char_type using the simplest reasonable transformation.</p>

<p>do_widen() is a hook for a derived facet to change the behavior of widening. do_widen() must always return the same result for the same input.</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char to convert.</p>
<p><b>Returns</b></p>
<p>The converted char_type</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, <b>std::ctype&lt; char &gt;</b>, <b>std::ctype&lt; wchar_t &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p>
<p>Referenced by <b>std::mask&lt; _CharT &gt;::widen()</b>, and <b>std::mask&lt; _CharT &gt;::widen()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual const char * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::do_widen (const char * __lo, const char * __hi, <b>char_type</b> * __to) const [protected], [pure virtual]</h3>
<p>Widen char array. This function converts each char in the input to char_type using the simplest reasonable transformation.</p>

<p>do_widen() is a hook for a derived facet to change the behavior of widening. do_widen() must always return the same result for the same input.</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__to</i> Pointer to the destination array.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>
<p>Implemented in <b>std::ctype&lt; _CharT &gt;</b>, and <b>std::mask&lt; _CharT &gt;</b>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::is (const <b>char_type</b> * __lo, const <b>char_type</b> * __hi, mask * __vec) const [inline]</h3>
<p>Return a mask array. This function finds the mask for each char_type in the range [lo,hi) and successively writes it to vec. vec must have as many elements as the char array. It does so by returning the value of ctype&lt;char_type&gt;::do_is().</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__vec</i> Pointer to an array of mask storage.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; bool <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::is (mask __m, <b>char_type</b> __c) const [inline]</h3>
<p>Test char_type classification. This function finds a mask M for <i>__c</i> and compares it to mask <i>__m</i>. It does so by returning the value of ctype&lt;char_type&gt;::do_is().</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to compare the mask of.
<br/>
<i>__m</i> The mask to compare against.</p>
<p><b>Returns</b></p>
<p>(M &amp; __m) != 0.</p>
<p>Referenced by <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>.</p> <h3>template&lt;typename _CharT&gt; char <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::narrow (<b>char_type</b> __c, char __dfault) const [inline]</h3>
<p>Narrow char_type to char. This function converts the char_type to char using the simplest reasonable transformation. If the conversion fails, dfault is returned instead. It does so by returning ctype&lt;char_type&gt;::do_narrow(__c).</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.
<br/>
<i>__dfault</i> Char to return if conversion fails.</p>
<p><b>Returns</b></p>
<p>The converted char.</p>
<p>Referenced by <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>, and <b>std::time_put&lt; _CharT, _OutIter &gt;::put()</b>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::narrow (const <b>char_type</b> * __lo, const <b>char_type</b> * __hi, char __dfault, char * __to) const [inline]</h3>
<p>Narrow array to char array. This function converts each char_type in the input to char using the simplest reasonable transformation and writes the results to the destination array. For any char_type in the input that cannot be converted, <i>dfault</i> is used instead. It does so by returning ctype&lt;char_type&gt;::do_narrow(__lo, __hi, __dfault, __to).</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__dfault</i> Char to use if conversion fails.
<br/>
<i>__to</i> Pointer to the destination array.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::scan_is (mask __m, const <b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [inline]</h3>
<p>Find char_type matching a mask. This function searches for and returns the first char_type c in [lo,hi) for which is(m,c) is true. It does so by returning ctype&lt;char_type&gt;::do_scan_is().</p>

<p><b>Parameters</b></p>
<p><i>__m</i> The mask to compare against.
<br/>
<i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p>Pointer to matching char_type if found, else <i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::scan_not (mask __m, const <b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [inline]</h3>
<p>Find char_type not matching a mask. This function searches for and returns the first char_type c in [lo,hi) for which is(m,c) is false. It does so by returning ctype&lt;char_type&gt;::do_scan_not().</p>

<p><b>Parameters</b></p>
<p><i>__m</i> The mask to compare against.
<br/>
<i>__lo</i> Pointer to first char in range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p>Pointer to non-matching char if found, else <i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::tolower (<b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [inline]</h3>
<p>Convert array to lowercase. This function converts each char_type in the range [__lo,__hi) to lowercase if possible. Other elements remain untouched. It does so by returning ctype&lt;char_type&gt;:: do_tolower(__lo, __hi).</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::tolower (<b>char_type</b> __c) const [inline]</h3>
<p>Convert to lowercase. This function converts the argument to lowercase if possible. If not possible (for example, '2'), returns the argument. It does so by returning ctype&lt;char_type&gt;::do_tolower(c).</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.</p>
<p><b>Returns</b></p>
<p>The lowercase char_type if convertible, else <i>__c</i>.</p>
<p>Referenced by <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>.</p> <h3>template&lt;typename _CharT&gt; const <b>char_type</b> * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::toupper (<b>char_type</b> * __lo, const <b>char_type</b> * __hi) const [inline]</h3>
<p>Convert array to uppercase. This function converts each char_type in the range [lo,hi) to uppercase if possible. Other elements remain untouched. It does so by returning ctype&lt;char_type&gt;:: do_toupper(lo, hi).</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p> <h3>template&lt;typename _CharT&gt; <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::toupper (<b>char_type</b> __c) const [inline]</h3>
<p>Convert to uppercase. This function converts the argument to uppercase if possible. If not possible (for example, '2'), returns the argument. It does so by returning ctype&lt;char_type&gt;::do_toupper().</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char_type to convert.</p>
<p><b>Returns</b></p>
<p>The uppercase char_type if convertible, else <i>__c</i>.</p>
<p>Referenced by <b>std::time_get&lt; _CharT, _InIter &gt;::get()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>char_type</b> <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::widen (char __c) const [inline]</h3>
<p>Widen char to char_type. This function converts the char argument to char_type using the simplest reasonable transformation. It does so by returning ctype&lt;char_type&gt;::do_widen(c).</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__c</i> The char to convert.</p>
<p><b>Returns</b></p>
<p>The converted char_type.</p>
<p>Referenced by <b>std::money_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::money_put&lt; _CharT, _OutIter &gt;::do_put()</b>, and <b>std::time_put&lt; _CharT, _OutIter &gt;::do_put()</b>.</p> <h3>template&lt;typename _CharT&gt; const char * <b>std::__ctype_abstract_base</b>&lt; _CharT &gt;::widen (const char * __lo, const char * __hi, <b>char_type</b> * __to) const [inline]</h3>
<p>Widen array to char_type. This function converts each char in the input to char_type using the simplest reasonable transformation. It does so by returning ctype&lt;char_type&gt;::do_widen(c).</p>

<p>Note: this is not what you want for codepage conversions. See codecvt for that.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Pointer to start of range.
<br/>
<i>__hi</i> Pointer to end of range.
<br/>
<i>__to</i> Pointer to the destination array.</p>
<p><b>Returns</b></p>
<p><i>__hi</i>.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
