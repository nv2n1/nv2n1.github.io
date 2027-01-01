---
title: "__gnu_parallel::_Job(3)"
name: "__gnu_parallel-_job"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_job/"
description: "__gnu_parallel::_Job< _DifferenceTp > – One __job for a certain thread."
---

<p>__gnu_parallel::_Job&lt; _DifferenceTp &gt; – One __job for a certain thread.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;workstealing.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _DifferenceTp _DifferenceType</code></pre><h3>Public Attributes</h3><p>volatile _DifferenceType _M_first First element. volatile _DifferenceType _M_last Last element. volatile _DifferenceType _M_load Number of elements, i.e. _M_last-_M_first+1.</p><h2>Detailed Description</h2> <h3>template&lt;typename _DifferenceTp&gt;</h3>
<p>struct __gnu_parallel::_Job&lt; _DifferenceTp &gt;&quot;One __job for a certain thread.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _DifferenceTp&gt; volatile _DifferenceType <b>__gnu_parallel::_Job</b>&lt; _DifferenceTp &gt;::_M_first</h3>
<p>First element. Changed by owning and stealing thread. By stealing thread, always incremented.</p>
<p>Referenced by <b>__gnu_parallel::__for_each_template_random_access_workstealing()</b>.</p> <h3>template&lt;typename _DifferenceTp&gt; volatile _DifferenceType <b>__gnu_parallel::_Job</b>&lt; _DifferenceTp &gt;::_M_last</h3>
<p>Last element. Changed by owning thread only.</p>
<p>Referenced by <b>__gnu_parallel::__for_each_template_random_access_workstealing()</b>.</p> <h3>template&lt;typename _DifferenceTp&gt; volatile _DifferenceType <b>__gnu_parallel::_Job</b>&lt; _DifferenceTp &gt;::_M_load</h3>
<p>Number of elements, i.e. _M_last-_M_first+1. Changed by owning thread only.</p>
<p>Referenced by <b>__gnu_parallel::__for_each_template_random_access_workstealing()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
