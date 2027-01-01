---
title: "std::locale_facet(3)"
name: "std-locale_facet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-locale_facet/"
description: "std::locale::facet – Localization functionality base class."
---

<p>std::locale::facet – Localization functionality base class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_classes.h&gt;</code></pre><p>Inherited by std::__codecvt_abstract_base&lt; _InternT, _ExternT, encoding_state &gt;, std::__codecvt_abstract_base&lt; char, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; char16_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; char32_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; wchar_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; _Elem, char, mbstate_t &gt;, std::mask&lt; _CharT &gt;, std::__ctype_abstract_base&lt; wchar_t &gt;, std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;, std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;, std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;, std::__ctype_abstract_base&lt; _CharT &gt;, , , , , std::collate&lt; _CharT &gt;, std::ctype&lt; char &gt;, std::messages&lt; _CharT &gt;, std::money_get&lt; _CharT, _InIter &gt;, std::money_put&lt; _CharT, _OutIter &gt;, std::moneypunct&lt; _CharT, _Intl &gt;, and std::num_get&lt; _CharT, _InIter &gt;.</p><h3>Protected Member Functions</h3><p>facet (const facet &amp;)=delete facet (size_t __refs=0) throw () Facet constructor. virtual ~facet () Facet destructor. facet &amp; operator= (const facet &amp;)=delete</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Friends</h3><p>class locale class locale::_Impl</p><h2>Detailed Description</h2>
<p>Localization functionality base class.</p>
<p>The facet class is the base class for a localization feature, such as money, time, and number printing. It provides common support for facets and reference management.</p>

<p>Facets may not be copied or assigned.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::locale::facet::facet (size_t __refs = 0) [inline], [explicit], [protected]</h3>
<p>Facet constructor. This is the constructor provided by the standard. If refs is 0, the facet is destroyed when the last referencing locale is destroyed. Otherwise the facet will never be destroyed.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> The initial value for reference count.</p>
<p>Referenced by <b>std::collate&lt; _CharT &gt;::collate()</b>, <b>std::collate&lt; _CharT &gt;::collate()</b>, <b>std::messages&lt; _CharT &gt;::messages()</b>, <b>std::messages&lt; _CharT &gt;::messages()</b>, <b>std::money_get&lt; _CharT, _InIter &gt;::money_get()</b>, <b>std::money_put&lt; _CharT, _OutIter &gt;::money_put()</b>, <b>std::moneypunct&lt; _CharT, _Intl &gt;::moneypunct()</b>, <b>std::moneypunct&lt; _CharT, _Intl &gt;::moneypunct()</b>, <b>std::moneypunct&lt; _CharT, _Intl &gt;::moneypunct()</b>, <b>std::num_get&lt; _CharT, istreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::num_get()</b>, <b>std::num_put&lt; _CharT, ostreambuf_iterator&lt; _CharT, _Traits &gt; &gt;::num_put()</b>, <b>std::numpunct&lt; _CharT &gt;::numpunct()</b>, <b>std::numpunct&lt; _CharT &gt;::numpunct()</b>, <b>std::numpunct&lt; _CharT &gt;::numpunct()</b>, <b>std::time_get&lt; _CharT, _InIter &gt;::time_get()</b>, <b>std::time_put&lt; _CharT, _OutIter &gt;::time_put()</b>, and <b>~facet()</b>.</p> <h3>virtual std::locale::facet::~facet () [protected], [virtual]</h3>
<p>Facet destructor.</p>
<p>References <b>facet()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
