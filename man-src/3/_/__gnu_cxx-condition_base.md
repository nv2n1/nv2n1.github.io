---
title: "__gnu_cxx::condition_base(3)"
name: "__gnu_cxx-condition_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-condition_base/"
description: "__gnu_cxx::condition_base – Base struct for condition policy."
---

<p>__gnu_cxx::condition_base – Base struct for condition policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;throw_allocator.h&gt;</code></pre><p>Inherited by __gnu_cxx::limit_condition, and __gnu_cxx::random_condition.</p><h3>Public Member Functions</h3><p>condition_base (const condition_base &amp;)=default condition_base &amp; operator= (const condition_base &amp;)=default</p><h2>Detailed Description</h2>
<p>Base struct for condition policy.</p>
<p>Requires a public member function with the signature void throw_conditionally()</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
