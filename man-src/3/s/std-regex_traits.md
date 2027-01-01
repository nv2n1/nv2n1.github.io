---
title: "std::regex_traits(3)"
name: "std-regex_traits"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-regex_traits/"
description: "std::regex_traits< _Ch_type > – Describes aspects of a regular expression."
---

<p>std::regex_traits&lt; _Ch_type &gt; – Describes aspects of a regular expression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _RegexMask char_class_type
typedef _Ch_type char_type
typedef std::locale locale_type
typedef std::basic_string&lt; char_type &gt; string_type</code></pre><h3>Public Member Functions</h3><p>regex_traits () Constructs a default traits object. locale_type getloc () const Gets a copy of the current locale in use by the regex_traits object. locale_type imbue (locale_type __loc) Imbues the regex_traits object with a copy of a new locale. bool isctype (_Ch_type __c, char_class_type __f) const Determines if c is a member of an identified class. template&lt;typename _Fwd_iter&gt; char_class_type lookup_classname (_Fwd_iter __first, _Fwd_iter __last, bool __icase=false) const Maps one or more characters to a named character classification. template&lt;typename _Fwd_iter&gt; string_type lookup_collatename (_Fwd_iter __first, _Fwd_iter __last) const Gets a collation element by name. template&lt;typename _Fwd_iter&gt; string_type transform (_Fwd_iter __first, _Fwd_iter __last) const Gets a sort key for a character sequence. template&lt;typename _Fwd_iter&gt; string_type transform_primary (_Fwd_iter __first, _Fwd_iter __last) const Gets a sort key for a character sequence, independent of case. char_type translate (char_type __c) const Performs the identity translation. char_type translate_nocase (char_type __c) const Translates a character into a case-insensitive equivalent. int value (_Ch_type __ch, int __radix) const Converts a digit to an int.</p><h3>Static Public Member Functions</h3><p>static std::size_t length (const char_type *__p) Gives the length of a C-style string starting at __p.</p><h3>Protected Attributes</h3><p>locale_type _M_locale</p><h2>Detailed Description</h2> <h3>template&lt;typename _Ch_type&gt;</h3>
<p>class std::regex_traits&lt; _Ch_type &gt;&quot;Describes aspects of a regular expression.</p>
<p>A regular expression traits class that satisfies the requirements of section [28.7].</p>

<p>The class regex is parameterized around a set of related types and functions used to complete the definition of its semantics. This class satisfies the requirements of such a traits class.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Ch_type&gt; <b>std::regex_traits</b>&lt; _Ch_type &gt;::regex_traits () [inline]</h3>
<p>Constructs a default traits object.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Ch_type&gt; locale_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::getloc () const [inline]</h3>
<p>Gets a copy of the current locale in use by the regex_traits object.</p> <h3>template&lt;typename _Ch_type&gt; locale_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::imbue (locale_type __loc) [inline]</h3>
<p>Imbues the regex_traits object with a copy of a new locale.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> A locale.</p>
<p><b>Returns</b></p>
<p>a copy of the previous locale in use by the regex_traits object.</p>
<p><b>Note</b></p>
<p>Calling imbue with a different locale than the one currently in use invalidates all cached data held by *this.</p> <h3>template&lt;typename _Ch_type&gt; bool <b>std::regex_traits</b>&lt; _Ch_type &gt;::isctype (_Ch_type __c, char_class_type __f) const</h3>
<p>Determines if c is a member of an identified class.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> a character.
<br/>
<i>__f</i> a class type (as returned from lookup_classname).</p>
<p><b>Returns</b></p>
<p>true if the character __c is a member of the classification represented by __f, false otherwise.</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_cast</i> if the current locale does not have a ctype facet.</p> <h3>template&lt;typename _Ch_type&gt; std::size_t <b>std::regex_traits</b>&lt; _Ch_type &gt;::length (const char_type * __p) [inline], [static]</h3>
<p>Gives the length of a C-style string starting at __p.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> a pointer to the start of a character sequence.</p>
<p><b>Returns</b></p>
<p>the number of characters between *__p and the first default-initialized value of type char_type. In other words, uses the C-string algorithm for determining the length of a sequence of characters.</p> <h3>template&lt;typename _Ch_type&gt; template&lt;typename _Fwd_iter&gt; char_class_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::lookup_classname (_Fwd_iter __first, _Fwd_iter __last, bool __icase = false) const</h3>
<p>Maps one or more characters to a named character classification.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> beginning of the character sequence.
<br/>
<i>__last</i> one-past-the-end of the character sequence.
<br/>
<i>__icase</i> ignores the case of the classification name.</p>
<p><b>Returns</b></p>
<p>an unspecified value that represents the character classification named by the character sequence designated by the iterator range [__first, __last). If icase is true, the returned mask identifies the classification regardless of the case of the characters to be matched (for example, [[:lower:]] is the same as [[:alpha:]]), otherwise a case-dependent classification is returned. The value returned shall be independent of the case of the characters in the character sequence. If the name is not recognized then returns a value that compares equal to 0.</p>
<p>At least the following names (or their wide-character equivalent) are supported.</p>
<ul> <li>d</li> <li>w</li> <li>s</li> <li>alnum</li> <li>alpha</li> <li>blank</li> <li>cntrl</li> <li>digit</li> <li>graph</li> <li>lower</li> <li>print</li> <li>punct</li> <li>space</li> <li>upper</li> <li>xdigit</li>
</ul> <h3>template&lt;typename _Ch_type&gt; template&lt;typename _Fwd_iter&gt; string_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::lookup_collatename (_Fwd_iter __first, _Fwd_iter __last) const</h3>
<p>Gets a collation element by name.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> beginning of the collation element name.
<br/>
<i>__last</i> one-past-the-end of the collation element name.</p>
<p><b>Returns</b></p>
<p>a sequence of one or more characters that represents the collating element consisting of the character sequence designated by the iterator range [__first, __last). Returns an empty string if the character sequence is not a valid collating element.</p> <h3>template&lt;typename _Ch_type&gt; template&lt;typename _Fwd_iter&gt; string_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::transform (_Fwd_iter __first, _Fwd_iter __last) const [inline]</h3>
<p>Gets a sort key for a character sequence.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> beginning of the character sequence.
<br/>
<i>__last</i> one-past-the-end of the character sequence.</p>
<p>Returns a sort key for the character sequence designated by the iterator range [F1, F2) such that if the character sequence [G1, G2) sorts before the character sequence [H1, H2) then v.transform(G1, G2) &lt; v.transform(H1, H2).</p>

<p>What this really does is provide a more efficient way to compare a string to multiple other strings in locales with fancy collation rules and equivalence classes.</p>

<p><b>Returns</b></p>
<p>a locale-specific sort key equivalent to the input range.</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_cast</i> if the current locale does not have a collate facet.</p>
<p>Referenced by <b>std::regex_traits&lt; _CharT &gt;::transform_primary()</b>.</p> <h3>template&lt;typename _Ch_type&gt; template&lt;typename _Fwd_iter&gt; string_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::transform_primary (_Fwd_iter __first, _Fwd_iter __last) const [inline]</h3>
<p>Gets a sort key for a character sequence, independent of case.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> beginning of the character sequence.
<br/>
<i>__last</i> one-past-the-end of the character sequence.</p>
<p>Effects: if typeid(use_facet&lt;collate&lt;_Ch_type&gt; &gt;) == typeid(collate_byname&lt;_Ch_type&gt;) and the form of the sort key returned by collate_byname&lt;_Ch_type&gt;::transform(__first, __last) is known and can be converted into a primary sort key then returns that key, otherwise returns an empty string.</p>

<p><b>Todo</b></p>
<p>Implement this function correctly.</p> <h3>template&lt;typename _Ch_type&gt; char_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::translate (char_type __c) const [inline]</h3>
<p>Performs the identity translation.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> A character to the locale-specific character set.</p>
<p><b>Returns</b></p>
<p>__c.</p> <h3>template&lt;typename _Ch_type&gt; char_type <b>std::regex_traits</b>&lt; _Ch_type &gt;::translate_nocase (char_type __c) const [inline]</h3>
<p>Translates a character into a case-insensitive equivalent.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> A character to the locale-specific character set.</p>
<p><b>Returns</b></p>
<p>the locale-specific lower-case equivalent of __c.</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_cast</i> if the imbued locale does not support the ctype facet.</p> <h3>template&lt;typename _Ch_type&gt; int <b>std::regex_traits</b>&lt; _Ch_type &gt;::value (_Ch_type __ch, int __radix) const</h3>
<p>Converts a digit to an int.</p>
<p><b>Parameters</b></p>
<p><i>__ch</i> a character representing a digit.
<br/>
<i>__radix</i> the radix if the numeric conversion (limited to 8, 10, or 16).</p>
<p><b>Returns</b></p>
<p>the value represented by the digit __ch in base radix if the character __ch is a valid digit in base radix; otherwise returns -1.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
