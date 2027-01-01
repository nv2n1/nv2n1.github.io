---
title: "__gnu_parallel::_LoserTreeTraits(3)"
name: "__gnu_parallel-_losertreetraits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_losertreetraits/"
description: "__gnu_parallel::_LoserTreeTraits< _Tp > – Traits for determining whether the loser tree should use pointers or copies."
---

<p>__gnu_parallel::_LoserTreeTraits&lt; _Tp &gt; – Traits for determining whether the loser tree should use pointers or copies.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_merge.h&gt;</code></pre><h3>Static Public Attributes</h3><p>static const bool _M_use_pointer True iff to use pointers instead of values in loser trees.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct __gnu_parallel::_LoserTreeTraits&lt; _Tp &gt;&quot;Traits for determining whether the loser tree should use pointers or copies.</p>
<p>The field &quot;_M_use_pointer&quot; is used to determine whether to use pointers in he loser trees or whether to copy the values into the loser tree.</p>

<p>The default behavior is to use pointers if the data type is 4 times as big as the pointer to it.</p>

<p>Specialize for your data type to customize the behavior.</p>

<p>Example:</p>

<p>template&lt;&gt; struct _LoserTreeTraits&lt;int&gt; { static const bool _M_use_pointer = false; };</p>

<p>template&lt;&gt; struct _LoserTreeTraits&lt;heavyweight_type&gt; { static const bool _M_use_pointer = true; };</p>

<p><b>Parameters</b></p>
<p><i>_Tp</i> type to give the loser tree traits for.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _Tp&gt; const bool <b>__gnu_parallel::_LoserTreeTraits</b>&lt; _Tp &gt;::_M_use_pointer [static]</h3>
<p>True iff to use pointers instead of values in loser trees. The default behavior is to use pointers if the data type is four times as big as the pointer to it.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
