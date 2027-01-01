---
title: "__gnu_parallel::__adjacent_difference_selector(3)"
name: "__gnu_parallel-__adjacent_difference_selector"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-__adjacent_difference_selector/"
description: "__gnu_parallel::__adjacent_difference_selector< _It > – Selector that returns the difference between two adjacent __elements."
---

<p>__gnu_parallel::__adjacent_difference_selector&lt; _It &gt; – Selector that returns the difference between two adjacent __elements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;for_each_selectors.h&gt;</code></pre><p>Inherits __gnu_parallel::__generic_for_each_selector&lt; _It &gt;.</p><h3>Public Member Functions</h3><pre><code>template&lt;typename _Op&gt; bool operator() (_Op &amp;__o, _It __i)</code></pre><h3>Public Attributes</h3><p>_It _M_finish_iterator _Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p><h2>Detailed Description</h2> <h3>template&lt;typename _It&gt;</h3>
<p>struct __gnu_parallel::__adjacent_difference_selector&lt; _It &gt;&quot;Selector that returns the difference between two adjacent __elements.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _It&gt; _It <b>__gnu_parallel::__generic_for_each_selector</b>&lt; _It &gt;::_M_finish_iterator [inherited]</h3>
<p>_Iterator on last element processed; needed for some algorithms (e. g. std::transform()).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
