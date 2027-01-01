---
title: "std::__detail::_Executor(3)"
name: "std-__detail-_executor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__detail-_executor/"
description: "std::__detail::_Executor< _BiIter, _Alloc, _TraitsT, __dfs_mode > – Takes a regex and an input string and does the matching."
---

<p>std::__detail::_Executor&lt; _BiIter, _Alloc, _TraitsT, __dfs_mode &gt; – Takes a regex and an input string and does the matching.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex_executor.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef iterator_traits&lt; _BiIter &gt;::value_type _CharT
typedef _TraitsT::char_class_type _ClassT
typedef regex_constants::match_flag_type _FlagT
typedef _NFA&lt; _TraitsT &gt; _NFAT
typedef basic_regex&lt; _CharT, _TraitsT &gt; _RegexT
typedef std::vector&lt; sub_match&lt; _BiIter &gt;, _Alloc &gt; _ResultsVec</code></pre><h3>Public Member Functions</h3><pre><code>_Executor (_BiIter __begin, _BiIter __end, _ResultsVec &amp;__results, const _RegexT &amp;__re, _FlagT __flags)
bool _M_match ()
bool _M_search ()
bool _M_search_from_first ()</code></pre><h3>Public Attributes</h3><p>_BiIter _M_begin _ResultsVec _M_cur_results _BiIter _M_current const _BiIter _M_end _FlagT _M_flags bool _M_has_sol const _NFAT &amp; _M_nfa const _RegexT &amp; _M_re vector&lt; pair&lt; _BiIter, int &gt; &gt; _M_rep_count _ResultsVec &amp; _M_results _State_info&lt; __search_mode, _ResultsVec &gt; _M_states</p><h2>Detailed Description</h2> <h3>template&lt;typename _BiIter, typename _Alloc, typename _TraitsT, bool __dfs_mode&gt;</h3>
<p>class std::__detail::_Executor&lt; _BiIter, _Alloc, _TraitsT, __dfs_mode &gt;&quot;Takes a regex and an input string and does the matching.</p>
<p>The _Executor class has two modes: DFS mode and BFS mode, controlled by the template parameter __dfs_mode.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
