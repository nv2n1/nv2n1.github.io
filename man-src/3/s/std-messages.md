---
title: "std::messages(3)"
name: "std-messages"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-messages/"
description: "std::messages< _CharT > – Primary class template messages."
---

<p>std::messages&lt; _CharT &gt; – Primary class template messages.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_facets_nonio.h&gt;</code></pre><p>Inherits std::locale::facet, and std::messages_base.</p><p>Inherited by std::messages_byname&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef int catalog
typedef _CharT char_type
Public typedefs. typedef basic_string&lt; _CharT &gt; string_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>messages (__c_locale __cloc, const char *__s, size_t __refs=0) Internal constructor. Not for general use. messages (size_t __refs=0) Constructor performs initialization. void close (catalog __c) const string_type get (catalog __c, int __set, int __msgid, const string_type &amp;__s) const catalog open (const basic_string&lt; char &gt; &amp;, const locale &amp;, const char *) const catalog open (const basic_string&lt; char &gt; &amp;__s, const locale &amp;__loc) const</p><h3>Static Public Attributes</h3><p>static locale::id id Numpunct facet id.</p><h3>Protected Member Functions</h3><p>virtual ~messages () Destructor. string_type _M_convert_from_char (char *) const char * _M_convert_to_char (const string_type &amp;__msg) const virtual void do_close (catalog) const void do_close (catalog) const void do_close (catalog) const string do_get (catalog, int, int, const string &amp;) const Specializations for required instantiations. virtual string_type do_get (catalog, int, int, const string_type &amp;__dfault) const wstring do_get (catalog, int, int, const wstring &amp;) const virtual catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const messages&lt; wchar_t &gt;::catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const messages&lt; char &gt;::catalog do_open (const basic_string&lt; char &gt; &amp;, const locale &amp;) const</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Protected Attributes</h3><p>__c_locale _M_c_locale_messages const char * _M_name_messages</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>class std::messages&lt; _CharT &gt;&quot;Primary class template messages.</p>
<p>This facet encapsulates the code to retrieve messages from message catalogs. The only thing defined by the standard for this facet is the interface. All underlying functionality is implementation-defined.</p>

<p>This library currently implements 3 versions of the message facet. The first version (gnu) is a wrapper around gettext, provided by libintl. The second version (ieee) is a wrapper around catgets. The final version (default) does no actual translation. These implementations are only provided for char and wchar_t instantiations.</p>

<p>The messages template uses protected virtual functions to provide the actual results. The public accessors forward the call to the virtual functions. These virtual functions are hooks for developers to implement the behavior they require from the messages facet.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT&gt; typedef _CharT <b>std::messages</b>&lt; _CharT &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT&gt; typedef <b>basic_string</b>&lt;_CharT&gt; <b>std::messages</b>&lt; _CharT &gt;::string_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>std::messages</b>&lt; _CharT &gt;::messages (size_t __refs = 0) [explicit]</h3>
<p>Constructor performs initialization. This is the constructor provided by the standard.</p>

<p><b>Parameters</b></p>
<p><i>__refs</i> Passed to the base facet class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>std::messages</b>&lt; _CharT &gt;::messages (__c_locale __cloc, const char * __s, size_t __refs = 0) [explicit]</h3>
<p>Internal constructor. Not for general use. This is a constructor for use by the library itself to set up new locales.</p>

<p><b>Parameters</b></p>
<p><i>__cloc</i> The C locale.
<br/>
<i>__s</i> The name of a locale.
<br/>
<i>__refs</i> Refcount to pass to the base class.</p>
<p>References <b>std::locale::facet::facet()</b>.</p> <h3>template&lt;typename _CharT&gt; <b>std::messages</b>&lt; _CharT &gt;::~<b>messages</b> () [protected], [virtual]</h3>
<p>Destructor.</p> <h2>Member Function Documentation</h2> <h3><b>string</b> <b>std::messages</b>&lt; char &gt;::do_get (catalog , int , int , const <b>string</b> &amp; ) const [protected]</h3>
<p>Specializations for required instantiations.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT&gt; <b>locale::id</b> <b>std::messages</b>&lt; _CharT &gt;::id [static]</h3>
<p>Numpunct facet id.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
