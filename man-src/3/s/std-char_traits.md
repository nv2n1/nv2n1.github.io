---
title: "std::char_traits(3)"
name: "std-char_traits"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-char_traits/"
description: "std::char_traits< _CharT > – Basis for explicit traits specializations."
---

<p>std::char_traits&lt; _CharT &gt; – Basis for explicit traits specializations.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;char_traits.h&gt;</code></pre><p>Inherits __gnu_cxx::char_traits&lt; _CharT &gt;.</p><p>Inherited by __gnu_cxx::encoding_char_traits&lt; _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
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
static constexpr int_type to_int_type (const char_type &amp;__c)</code></pre><h2>Detailed Description</h2> <h3>template&lt;class _CharT&gt;</h3>
<p>struct std::char_traits&lt; _CharT &gt;&quot;Basis for explicit traits specializations.</p>

<p><b>Note</b></p>
<p>For any given actual character type, this definition is probably wrong. Since this is just a thin wrapper around __gnu_cxx::char_traits, it is possible to achieve a more appropriate definition by specializing __gnu_cxx::char_traits.</p>
<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/strings.html#strings.string.character_types for advice on how to make use of this class for <i>unusual</i> character types. Also, check out include/ext/pod_char_traits.h.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
