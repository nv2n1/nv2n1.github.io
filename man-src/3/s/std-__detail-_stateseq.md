---
title: "std::__detail::_StateSeq(3)"
name: "std-__detail-_stateseq"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_stateseq/"
description: "std::__detail::_StateSeq< _TraitsT > – Describes a sequence of one or more _State, its current start and end(s). This structure contains fragments of an NFA during construction."
---

<p>std::__detail::_StateSeq&lt; _TraitsT &gt; – Describes a sequence of one or more _State, its current start and end(s). This structure contains fragments of an NFA during construction.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_automaton.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _NFA&lt; _TraitsT &gt; _RegexT</code></pre><h3>Public Member Functions</h3><pre><code>_StateSeq (_RegexT &amp;__nfa, _StateIdT __s)
_StateSeq (_RegexT &amp;__nfa, _StateIdT __s, _StateIdT __end)
void _M_append (_StateIdT __id)
void _M_append (const _StateSeq &amp;__s)
_StateSeq _M_clone ()</code></pre><h3>Public Attributes</h3><p>_StateIdT _M_end _RegexT &amp; _M_nfa _StateIdT _M_start</p><h2>Detailed Description</h2> <h3>template&lt;typename _TraitsT&gt;</h3>
<p>class std::__detail::_StateSeq&lt; _TraitsT &gt;&quot;Describes a sequence of one or more _State, its current start and end(s). This structure contains fragments of an NFA during construction.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
