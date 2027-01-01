---
title: "std::__detail::_Compiler(3)"
name: "std-__detail-_compiler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_compiler/"
description: "std::__detail::_Compiler< _TraitsT > – Builds an NFA from an input iterator range."
---

<p>std::__detail::_Compiler&lt; _TraitsT &gt; – Builds an NFA from an input iterator range.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_compiler.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _TraitsT::char_type _CharT
typedef regex_constants::syntax_option_type _FlagT
typedef _NFA&lt; _TraitsT &gt; _RegexT</code></pre><h3>Public Member Functions</h3><p>_Compiler (const _CharT *__b, const _CharT *__e, const typename _TraitsT::locale_type &amp;__traits, _FlagT __flags) shared_ptr&lt; const _RegexT &gt; _M_get_nfa () noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _TraitsT&gt;</h3>
<p>class std::__detail::_Compiler&lt; _TraitsT &gt;&quot;Builds an NFA from an input iterator range.</p>
<p>The _TraitsT type should fulfill requirements [28.3].</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
