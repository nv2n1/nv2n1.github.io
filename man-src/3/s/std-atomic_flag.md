---
title: "std::atomic_flag(3)"
name: "std-atomic_flag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-atomic_flag/"
description: "std::atomic_flag – atomic_flag"
---

<p>std::atomic_flag – atomic_flag</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic_base.h&gt;</code></pre><p>Inherits std::__atomic_flag_base.</p><h3>Public Member Functions</h3><p>constexpr atomic_flag (bool __i) noexcept atomic_flag (const atomic_flag &amp;)=delete void clear (memory_order __m=memory_order_seq_cst) noexcept void clear (memory_order __m=memory_order_seq_cst) volatile noexcept atomic_flag &amp; operator= (const atomic_flag &amp;) volatile =delete atomic_flag &amp; operator= (const atomic_flag &amp;)=delete bool test_and_set (memory_order __m=memory_order_seq_cst) noexcept bool test_and_set (memory_order __m=memory_order_seq_cst) volatile noexcept</p><h3>Public Attributes</h3><p>__atomic_flag_data_type _M_i</p><h2>Detailed Description</h2>
<p>atomic_flag</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
