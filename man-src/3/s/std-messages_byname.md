---
title: "std::messages_byname(3)"
name: "std-messages_byname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-messages_byname/"
description: "std::messages_byname< _CharT > – class messages_byname [22.2.7.2]."
---

<p>std::messages_byname&lt; _CharT &gt; – class messages_byname [22.2.7.2].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::messages&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef int catalog
typedef _CharT char_type
typedef basic_string&lt; _CharT &gt; string_type</code></pre><h3>Public Member Functions</h3><p>messages_byname (const char *__s, size_t __refs=0) messages_byname (const string &amp;__s, size_t __refs=0) void close (catalog __c) const string_type get (catalog __c, int __set, int __msgid, const string_type &amp;__s) const catalog open (const basic_string&lt; char &gt; &amp;, const locale &amp;, const char *) const catalog open (const basic_string&lt; char &gt; &amp;__s, const locale &amp;__loc) const</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>string_type _M_convert_from_char (char *) const char * _M_convert_to_char (const string_type &amp;__msg) const virtual void do_close (catalog) const void do_close (catalog) const void do_close (catalog) const string do_get (catalog, int, int, const string &amp;) const Specializations for required instantiations. virtual string_type do_get (catalog, int, int, const string_type &amp;__dfault) const wstring do_get (catalog, int, int, const wstring &amp;) const virtual catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const messages&lt; wchar_t &gt;::catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const messages&lt; char &gt;::catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Protected Attributes</h3><p>__c_locale _M_c_locale_messages const char * _M_name_messages</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::messages_byname&lt; _CharT &gt;&quot;class messages_byname [22.2.7.2].</p> <h2>Member Function Documentation</h2> <h3><b>string</b> <b>std::messages</b>&lt; char &gt;::do_get (catalog , int , int , const <b>string</b> &amp; ) const [protected], [inherited]</h3>
<p>Specializations for required instantiations.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>locale::id</b> <b>std::messages</b>&lt; _CharT &gt;::id [static], [inherited]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
