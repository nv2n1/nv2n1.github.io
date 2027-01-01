---
title: "std::collate(3)"
name: "std-collate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-collate/"
description: "std::collate< _CharT > – Facet for localized string comparison."
---

<p>std::collate&lt; _CharT &gt; – Facet for localized string comparison.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_classes.h&gt;</code></pre><p>Inherits std::locale::facet.</p><p>Inherited by std::collate_byname&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
Public typedefs. typedef basic_string&lt; _CharT &gt; string_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>collate (__c_locale __cloc, size_t __refs=0) Internal constructor. Not for general use. collate (size_t __refs=0) Constructor performs initialization. int _M_compare (const _CharT *, const _CharT *) const throw () int _M_compare (const char *, const char *) const throw() int _M_compare (const wchar_t *, const wchar_t *) const throw() size_t _M_transform (_CharT *, const _CharT *, size_t) const throw () size_t _M_transform (char *, const char *, size_t) const throw() size_t _M_transform (wchar_t *, const wchar_t *, size_t) const throw() int compare (const _CharT *__lo1, const _CharT *__hi1, const _CharT *__lo2, const _CharT *__hi2) const Compare two strings. long hash (const _CharT *__lo, const _CharT *__hi) const Return hash of a string. string_type transform (const _CharT *__lo, const _CharT *__hi) const Transform string to comparable form.</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~collate () Destructor. virtual int do_compare (const _CharT *__lo1, const _CharT *__hi1, const _CharT *__lo2, const _CharT *__hi2) const Compare two strings. virtual long do_hash (const _CharT *__lo, const _CharT *__hi) const Return hash of a string. virtual string_type do_transform (const _CharT *__lo, const _CharT *__hi) const Transform string to comparable form.</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Protected Attributes</h3><p>__c_locale _M_c_locale_collate</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::collate&lt; _CharT &gt;&quot;Facet for localized string comparison.</p>
<p>This facet encapsulates the code to compare strings in a localized manner.</p>

<p>The collate template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the collate facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT&gt; typedef _CharT <b>std::collate</b>&lt; _CharT &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT&gt; typedef <b>basic_string</b>&lt;_CharT&gt; <b>std::collate</b>&lt; _CharT &gt;::string_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>std::collate</b>&lt; _CharT &gt;::collate (size_t __refs = 0) [inline], [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>std::collate</b>&lt; _CharT &gt;::collate (__c_locale __cloc, size_t __refs = 0) [inline], [explicit]</h3>
<p>Internal constructor. Not for general use. This is a constructor for use by the library itself to set up new locales.</p>

<p><b>Parameters</b></p>
<p><i>__cloc</i> The C locale.
<br/>
<i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT&gt; virtual <b>std::collate</b>&lt; _CharT &gt;::~<b>collate</b> () [inline], [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT&gt; int <b>std::collate</b>&lt; _CharT &gt;::compare (const _CharT * __lo1, const _CharT * __hi1, const _CharT * __lo2, const _CharT * __hi2) const [inline]</h3>
<p>Compare two strings. This function compares two strings and returns the result by calling collate::do_compare().</p>

<p><b>Parameters</b></p>
<p><i>__lo1</i> Start of string 1.
<br/>
<i>__hi1</i> End of string 1.
<br/>
<i>__lo2</i> Start of string 2.
<br/>
<i>__hi2</i> End of string 2.</p>
<p><b>Returns</b></p>
<p>1 if string1 &gt; string2, -1 if string1 &lt; string2, else 0.</p>
<p>References <b>do_compare()</b>.</p> <h3>template&lt;typename _CharT&gt; int <b>std::collate</b>&lt; _CharT &gt;::do_compare (const _CharT * __lo1, const _CharT * __hi1, const _CharT * __lo2, const _CharT * __hi2) const [protected], [virtual]</h3>
<p>Compare two strings. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>compare().</p>
<p><b>Parameters</b></p>
<p><i>__lo1</i> Start of string 1.
<br/>
<i>__hi1</i> End of string 1.
<br/>
<i>__lo2</i> Start of string 2.
<br/>
<i>__hi2</i> End of string 2.</p>
<p><b>Returns</b></p>
<p>1 if string1 &gt; string2, -1 if string1 &lt; string2, else 0.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>, <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::data()</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::length()</b>.</p>
<p>Referenced by <b>compare()</b>.</p> <h3>template&lt;typename _CharT&gt; long <b>std::collate</b>&lt; _CharT &gt;::do_hash (const _CharT * __lo, const _CharT * __hi) const [protected], [virtual]</h3>
<p>Return hash of a string. This function computes and returns a hash on the input string. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Start of string.
<br/>
<i>__hi</i> End of string.</p>
<p><b>Returns</b></p>
<p>Hash value.</p>
<p>Referenced by <b>hash()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>collate</b>&lt; _CharT &gt;<b>::string_type</b> <b>std::collate</b>&lt; _CharT &gt;::do_transform (const _CharT * __lo, const _CharT * __hi) const [protected], [virtual]</h3>
<p>Transform string to comparable form. This function is a hook for derived classes to change the value returned.</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Start.
<br/>
<i>__hi</i> End.</p>
<p><b>Returns</b></p>
<p>transformed string.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::c_str()</b>, <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::data()</b>, <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::length()</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::push_back()</b>.</p>
<p>Referenced by <b>transform()</b>.</p> <h3>template&lt;typename _CharT&gt; long <b>std::collate</b>&lt; _CharT &gt;::hash (const _CharT * __lo, const _CharT * __hi) const [inline]</h3>
<p>Return hash of a string. This function computes and returns a hash on the input string. It does so by returning collate::do_hash().</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Start of string.
<br/>
<i>__hi</i> End of string.</p>
<p><b>Returns</b></p>
<p>Hash value.</p>
<p>References <b>do_hash()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>string_type</b> <b>std::collate</b>&lt; _CharT &gt;::transform (const _CharT * __lo, const _CharT * __hi) const [inline]</h3>
<p>Transform string to comparable form. This function is a wrapper for strxfrm functionality. It takes the input string and returns a modified string that can be directly compared to other transformed strings. In the C locale, this function just returns a copy of the input string. In some other locales, it may replace two chars with one, change a char for another, etc. It does so by returning collate::do_transform().</p>

<p><b>Parameters</b></p>
<p><i>__lo</i> Start of string.
<br/>
<i>__hi</i> End of string.</p>
<p><b>Returns</b></p>
<p>Transformed string_type.</p>
<p>References <b>do_transform()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>locale::id</b> <b>std::collate</b>&lt; _CharT &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
