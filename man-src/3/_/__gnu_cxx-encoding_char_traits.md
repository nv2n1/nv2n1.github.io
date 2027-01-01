---
title: "__gnu_cxx::encoding_char_traits(3)"
name: "__gnu_cxx-encoding_char_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-encoding_char_traits/"
description: "__gnu_cxx::encoding_char_traits< _CharT > – encoding_char_traits"
---

<p>__gnu_cxx::encoding_char_traits&lt; _CharT &gt; – encoding_char_traits</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;codecvt_specializations.h&gt;</code></pre><p>Inherits std::char_traits&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
typedef _Char_types&lt; _CharT &gt;::int_type int_type
typedef _Char_types&lt; _CharT &gt;::off_type off_type
typedef std::fpos&lt; state_type &gt; pos_type
typedef encoding_state state_type</code></pre><h3>Static Public Member Functions</h3><pre><code>static constexpr void assign (char_type &amp;__c1, const char_type &amp;__c2)
static constexpr char_type * assign (char_type *__s, std::size_t __n, char_type __a)
static constexpr int compare (const char_type *__s1, const char_type *__s2, std::size_t __n)
static constexpr char_type * copy (char_type *__s1, const char_type *__s2, std::size_t __n)
static constexpr int_type eof ()
static constexpr bool eq (const char_type &amp;__c1, const char_type &amp;__c2)
static constexpr bool eq_int_type (const int_type &amp;__c1, const int_type &amp;__c2)
static constexpr const char_type * find (const char_type *__s, std::size_t __n, const char_type &amp;__a)
static constexpr std::size_t length (const char_type *__s)
static constexpr bool lt (const char_type &amp;__c1, const char_type &amp;__c2)
static constexpr char_type * move (char_type *__s1, const char_type *__s2, std::size_t __n)
static constexpr int_type not_eof (const int_type &amp;__c)
static constexpr char_type to_char_type (const int_type &amp;__c)
static constexpr int_type to_int_type (const char_type &amp;__c)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>struct __gnu_cxx::encoding_char_traits&lt; _CharT &gt;&quot;encoding_char_traits</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
