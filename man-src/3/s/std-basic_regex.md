---
title: "std::basic_regex(3)"
name: "std-basic_regex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_regex/"
description: "std::basic_regex< _Ch_type, _Rx_traits >"
---

<p>std::basic_regex&lt; _Ch_type, _Rx_traits &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef regex_constants::syntax_option_type flag_type
typedef traits_type::locale_type locale_type
typedef traits_type::string_type string_type
typedef _Rx_traits traits_type
typedef _Ch_type value_type</code></pre><h3>Public Member Functions</h3><p>basic_regex () noexcept template&lt;typename _FwdIter&gt; basic_regex (_FwdIter __first, _FwdIter __last, flag_type __f=ECMAScript) Constructs a basic regular expression from the range [first, last) interpreted according to the flags in f. basic_regex (basic_regex &amp;&amp;__rhs) noexcept=default Move-constructs a basic regular expression. basic_regex (const _Ch_type *__p, flag_type __f=ECMAScript) Constructs a basic regular expression from the sequence [__p, __p + char_traits&lt;_Ch_type&gt;::length(__p)) interpreted according to the flags in __f. basic_regex (const _Ch_type *__p, std::size_t __len, flag_type __f=ECMAScript) Constructs a basic regular expression from the sequence [p, p + len) interpreted according to the flags in f. basic_regex (const basic_regex &amp;__rhs)=default Copy-constructs a basic regular expression. template&lt;typename _Ch_traits, typename _Ch_alloc&gt; basic_regex (const std::basic_string&lt; _Ch_type, _Ch_traits, _Ch_alloc &gt; &amp;__s, flag_type __f=ECMAScript) Constructs a basic regular expression from the string s interpreted according to the flags in f. basic_regex (initializer_list&lt; _Ch_type &gt; __l, flag_type __f=ECMAScript) Constructs a basic regular expression from an initializer list. ~basic_regex () Destroys a basic regular expression. template&lt;typename _InputIterator&gt; basic_regex &amp; assign (_InputIterator __first, _InputIterator __last, flag_type __flags=ECMAScript) Assigns a new regular expression to a regex object. basic_regex &amp; assign (basic_regex &amp;&amp;__rhs) noexcept Move-assigns one regular expression to another. basic_regex &amp; assign (const _Ch_type *__p, flag_type __flags=ECMAScript) Assigns a new regular expression to a regex object from a C-style null-terminated string containing a regular expression pattern. basic_regex &amp; assign (const _Ch_type *__p, size_t __len, flag_type __flags=ECMAScript) Assigns a new regular expression to a regex object from a C-style string containing a regular expression pattern. basic_regex &amp; assign (const basic_regex &amp;__rhs) noexcept Assigns one regular expression to another. template&lt;typename _Ch_traits, typename _Alloc&gt; basic_regex &amp; assign (const basic_string&lt; _Ch_type, _Ch_traits, _Alloc &gt; &amp;__s, flag_type __flags=ECMAScript) Assigns a new regular expression to a regex object from a string containing a regular expression pattern. basic_regex &amp; assign (initializer_list&lt; _Ch_type &gt; __l, flag_type __flags=ECMAScript) Assigns a new regular expression to a regex object. flag_type flags () const noexcept Gets the flags used to construct the regular expression or in the last call to assign(). locale_type getloc () const noexcept Gets the locale currently imbued in the regular expression object. locale_type imbue (locale_type __loc) Imbues the regular expression object with the given locale. unsigned int mark_count () const noexcept Gets the number of marked subexpressions within the regular expression. basic_regex &amp; operator= (basic_regex &amp;&amp;)=default Move-assigns one regular expression to another. basic_regex &amp; operator= (const _Ch_type *__p) Replaces a regular expression with a new one constructed from a C-style null-terminated string. basic_regex &amp; operator= (const basic_regex &amp;)=default Assigns one regular expression to another. template&lt;typename _Ch_traits, typename _Alloc&gt; basic_regex &amp; operator= (const basic_string&lt; _Ch_type, _Ch_traits, _Alloc &gt; &amp;__s) Replaces a regular expression with a new one constructed from a string. basic_regex &amp; operator= (initializer_list&lt; _Ch_type &gt; __l) Replaces a regular expression with a new one constructed from an initializer list. void swap (basic_regex &amp;__rhs) noexcept Swaps the contents of two regular expression objects.</p><h3>Static Public Attributes</h3><pre><code>Constants
std [28.8.1](1)</code></pre><p>static constexpr flag_type icase static constexpr flag_type nosubs static constexpr flag_type optimize static constexpr flag_type collate static constexpr flag_type ECMAScript static constexpr flag_type basic static constexpr flag_type extended static constexpr flag_type awk static constexpr flag_type grep static constexpr flag_type egrep static constexpr flag_type multiline</p><h3>Friends</h3><p>template&lt;typename _Bp, typename _Ap, typename _Cp, typename _Rp, __detail::_RegexExecutorPolicy, bool&gt; bool __detail::__regex_algo_impl (_Bp, _Bp, match_results&lt; _Bp, _Ap &gt; &amp;, const basic_regex&lt; _Cp, _Rp &gt; &amp;, regex_constants::match_flag_type) template&lt;typename, typename, typename, bool&gt; class __detail::_Executor</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _Ch_type, typename _Rx_traits&gt; void swap (basic_regex&lt; _Ch_type, _Rx_traits &gt; &amp;__lhs, basic_regex&lt; _Ch_type, _Rx_traits &gt; &amp;__rhs) noexcept Swaps the contents of two regular expression objects.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt;</h3>
<p>class std::basic_regex&lt; _Ch_type, _Rx_traits &gt;&quot;Objects of specializations of this class represent regular expressions constructed from sequences of character type _Ch_type.</p>

<p>Storage for the regular expression is allocated and deallocated as necessary by the member functions of this class.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex () [inline], [noexcept]</h3>
<p>Constructs a basic regular expression that does not match any character sequence.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (const _Ch_type * __p, <b>flag_type</b> __f = ECMAScript) [inline], [explicit]</h3>
<p>Constructs a basic regular expression from the sequence [__p, __p + char_traits&lt;_Ch_type&gt;::length(__p)) interpreted according to the flags in __f.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer to the start of a C-style null-terminated string containing a regular expression.
<br/>
<i>__f</i> Flags indicating the syntax rules and options.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __p is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (const _Ch_type * __p, std::size_t __len, <b>flag_type</b> __f = ECMAScript) [inline]</h3>
<p>Constructs a basic regular expression from the sequence [p, p + len) interpreted according to the flags in f.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer to the start of a string containing a regular expression.
<br/>
<i>__len</i> The length of the string containing the regular expression.
<br/>
<i>__f</i> Flags indicating the syntax rules and options.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __p is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (const basic_regex&lt; _Ch_type, _Rx_traits &gt; &amp; __rhs) [default]</h3>
<p>Copy-constructs a basic regular expression.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A regex object.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (basic_regex&lt; _Ch_type, _Rx_traits &gt; &amp;&amp; __rhs) [default], [noexcept]</h3>
<p>Move-constructs a basic regular expression.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A regex object.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;typename _Ch_traits, typename _Ch_alloc&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (const <b>std::basic_string</b>&lt; _Ch_type, _Ch_traits, _Ch_alloc &gt; &amp; __s, <b>flag_type</b> __f = ECMAScript) [inline], [explicit]</h3>
<p>Constructs a basic regular expression from the string s interpreted according to the flags in f.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A string containing a regular expression.
<br/>
<i>__f</i> Flags indicating the syntax rules and options.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __s is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;typename _FwdIter&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (_FwdIter __first, _FwdIter __last, <b>flag_type</b> __f = ECMAScript) [inline]</h3>
<p>Constructs a basic regular expression from the range [first, last) interpreted according to the flags in f.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> The start of a range containing a valid regular expression.
<br/>
<i>__last</i> The end of a range containing a valid regular expression.
<br/>
<i>__f</i> The format flags of the regular expression.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if [__first, __last) is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::basic_regex (<b>initializer_list</b>&lt; _Ch_type &gt; __l, <b>flag_type</b> __f = ECMAScript) [inline]</h3>
<p>Constructs a basic regular expression from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer list.
<br/>
<i>__f</i> The format flags of the regular expression.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __l is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::~<b>basic_regex</b> () [inline]</h3>
<p>Destroys a basic regular expression.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;typename _InputIterator&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (_InputIterator __first, _InputIterator __last, <b>flag_type</b> __flags = ECMAScript) [inline]</h3>
<p>Assigns a new regular expression to a regex object.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> The start of a range containing a valid regular expression.
<br/>
<i>__last</i> The end of a range containing a valid regular expression.
<br/>
<i>__flags</i> Syntax option flags.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if p does not contain a valid regular expression pattern interpreted according to __flags. If regex_error is thrown, the object remains unchanged.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (<b>basic_regex</b>&lt; _Ch_type, _Rx_traits &gt; &amp;&amp; __rhs) [inline], [noexcept]</h3>
<p>Move-assigns one regular expression to another.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> Another regular expression object.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (const _Ch_type * __p, <b>flag_type</b> __flags = ECMAScript) [inline]</h3>
<p>Assigns a new regular expression to a regex object from a C-style null-terminated string containing a regular expression pattern.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer to a C-style null-terminated string containing a regular expression pattern.
<br/>
<i>__flags</i> Syntax option flags.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __p does not contain a valid regular expression pattern interpreted according to __flags. If regex_error is thrown, *this remains unchanged.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (const _Ch_type * __p, size_t __len, <b>flag_type</b> __flags = ECMAScript) [inline]</h3>
<p>Assigns a new regular expression to a regex object from a C-style string containing a regular expression pattern.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer to a C-style string containing a regular expression pattern.
<br/>
<i>__len</i> The length of the regular expression pattern string.
<br/>
<i>__flags</i> Syntax option flags.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if p does not contain a valid regular expression pattern interpreted according to __flags. If regex_error is thrown, *this remains unchanged.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (const <b>basic_regex</b>&lt; _Ch_type, _Rx_traits &gt; &amp; __rhs) [inline], [noexcept]</h3>
<p>Assigns one regular expression to another.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> Another regular expression object.</p>
<p>Referenced by <b>std::basic_regex&lt; char &gt;::basic_regex()</b>, <b>std::basic_regex&lt; char &gt;::assign()</b>, <b>std::basic_regex&lt; char &gt;::operator=()</b>, <b>std::basic_regex&lt; char &gt;::operator=()</b>, and <b>std::basic_regex&lt; char &gt;::operator=()</b>.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;typename _Ch_traits, typename _Alloc&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (const <b>basic_string</b>&lt; _Ch_type, _Ch_traits, _Alloc &gt; &amp; __s, <b>flag_type</b> __flags = ECMAScript) [inline]</h3>
<p>Assigns a new regular expression to a regex object from a string containing a regular expression pattern.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A string containing a regular expression pattern.
<br/>
<i>__flags</i> Syntax option flags.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __s does not contain a valid regular expression pattern interpreted according to __flags. If regex_error is thrown, *this remains unchanged.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::assign (<b>initializer_list</b>&lt; _Ch_type &gt; __l, <b>flag_type</b> __flags = ECMAScript) [inline]</h3>
<p>Assigns a new regular expression to a regex object.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer list representing a regular expression.
<br/>
<i>__flags</i> Syntax option flags.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __l does not contain a valid regular expression pattern interpreted according to __flags. If regex_error is thrown, the object remains unchanged.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>flag_type</b> <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::flags () const [inline], [noexcept]</h3>
<p>Gets the flags used to construct the regular expression or in the last call to assign().</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; locale_type <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::getloc () const [inline], [noexcept]</h3>
<p>Gets the locale currently imbued in the regular expression object.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; locale_type <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::imbue (locale_type __loc) [inline]</h3>
<p>Imbues the regular expression object with the given locale.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> A locale.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; unsigned int <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::mark_count () const [inline], [noexcept]</h3>
<p>Gets the number of marked subexpressions within the regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::operator= (<b>basic_regex</b>&lt; _Ch_type, _Rx_traits &gt; &amp;&amp; ) [default]</h3>
<p>Move-assigns one regular expression to another.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::operator= (const _Ch_type * __p) [inline]</h3>
<p>Replaces a regular expression with a new one constructed from a C-style null-terminated string.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer to the start of a null-terminated C-style string containing a regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::operator= (const <b>basic_regex</b>&lt; _Ch_type, _Rx_traits &gt; &amp; ) [default]</h3>
<p>Assigns one regular expression to another.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; template&lt;typename _Ch_traits, typename _Alloc&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::operator= (const <b>basic_string</b>&lt; _Ch_type, _Ch_traits, _Alloc &gt; &amp; __s) [inline]</h3>
<p>Replaces a regular expression with a new one constructed from a string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A pointer to a string containing a regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; <b>basic_regex</b> &amp; <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::operator= (<b>initializer_list</b>&lt; _Ch_type &gt; __l) [inline]</h3>
<p>Replaces a regular expression with a new one constructed from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer list.</p>
<p><b>Exceptions</b></p>
<p><i>regex_error</i> if __l is not a valid regular expression.</p> <h3>template&lt;typename _Ch_type, typename _Rx_traits = regex_traits&lt;_Ch_type&gt;&gt; void <b>std::basic_regex</b>&lt; _Ch_type, _Rx_traits &gt;::swap (<b>basic_regex</b>&lt; _Ch_type, _Rx_traits &gt; &amp; __rhs) [inline], [noexcept]</h3>
<p>Swaps the contents of two regular expression objects.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> Another regular expression object.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
