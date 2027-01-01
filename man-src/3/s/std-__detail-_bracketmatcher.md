---
title: "std::__detail::_BracketMatcher(3)"
name: "std-__detail-_bracketmatcher"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_bracketmatcher/"
description: "std::__detail::_BracketMatcher< _TraitsT, __icase, __collate > – Matches a character range (bracket expression)."
---

<p>std::__detail::_BracketMatcher&lt; _TraitsT, __icase, __collate &gt; – Matches a character range (bracket expression).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_compiler.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _TraitsT::char_class_type _CharClassT
typedef _TransT::_CharT _CharT
typedef _TraitsT::string_type _StringT
typedef _TransT::_StrTransT _StrTransT
typedef _RegexTranslator&lt; _TraitsT, __icase, __collate &gt; _TransT</code></pre><h3>Public Member Functions</h3><p>_BracketMatcher (bool __is_non_matching, const _TraitsT &amp;__traits) void _M_add_char (_CharT __c) void _M_add_character_class (const _StringT &amp;__s, bool __neg) _StringT _M_add_collate_element (const _StringT &amp;__s) void _M_add_equivalence_class (const _StringT &amp;__s) void _M_make_range (_CharT __l, _CharT __r) void _M_ready () bool operator() (_CharT __ch) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _TraitsT, bool __icase, bool __collate&gt;</h3>
<p>struct std::__detail::_BracketMatcher&lt; _TraitsT, __icase, __collate &gt;&quot;Matches a character range (bracket expression).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
