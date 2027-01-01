---
title: "__gnu_cxx::char_traits(3)"
name: "__gnu_cxx-char_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-char_traits/"
description: "__gnu_cxx::char_traits< _CharT > – Base class used to implement std::char_traits."
---

<p>__gnu_cxx::char_traits&lt; _CharT &gt; – Base class used to implement std::char_traits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;char_traits.h&gt;</code></pre><p>Inherited by std::int_type&lt; char &gt;, std::pos_type&lt; char &gt;, std::off_type&lt; char &gt;, std::char_traits&lt; __gnu_cxx::character&lt; _Value, _Int, _St &gt; &gt;, std::char_traits&lt; char &gt;, std::char_traits&lt; char16_t &gt;, std::char_traits&lt; char32_t &gt;, std::char_traits&lt; wchar_t &gt;, and std::char_traits&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
typedef _Char_types&lt; _CharT &gt;::int_type int_type
typedef _Char_types&lt; _CharT &gt;::off_type off_type
typedef _Char_types&lt; _CharT &gt;::pos_type pos_type
typedef _Char_types&lt; _CharT &gt;::state_type state_type</code></pre><h3>Static Public Member Functions</h3><pre><code>static constexpr void assign (char_type &amp;__c1, const char_type &amp;__c2)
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
<p>struct __gnu_cxx::char_traits&lt; _CharT &gt;&quot;Base class used to implement std::char_traits.</p>

<p><b>Note</b></p>
<p>For any given actual character type, this definition is probably wrong. (Most of the member functions are likely to be right, but the int_type and state_type typedefs, and the eof() member function, are likely to be wrong.) The reason this class exists is so users can specialize it. Classes in namespace std may not be specialized for fundamental types, but classes in namespace __gnu_cxx may be.</p>
<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/strings.html#strings.string.character_types for advice on how to make use of this class for <i>unusual</i> character types. Also, check out include/ext/pod_char_traits.h.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
