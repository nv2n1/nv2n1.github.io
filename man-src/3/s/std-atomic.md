---
title: "std::atomic(3)"
name: "std-atomic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-atomic/"
description: "std::atomic< _Tp > – Generic atomic type, primary class template."
---

<p>std::atomic&lt; _Tp &gt; – Generic atomic type, primary class template.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic&gt;</code></pre><h3>Public Types</h3><p>using value_type</p><h3>Public Member Functions</h3><p>constexpr atomic (_Tp __i) noexcept atomic (const atomic &amp;)=delete bool compare_exchange_strong (_Tp &amp;__e, _Tp __i, memory_order __m=memory_order_seq_cst) noexcept bool compare_exchange_strong (_Tp &amp;__e, _Tp __i, memory_order __m=memory_order_seq_cst) volatile noexcept bool compare_exchange_strong (_Tp &amp;__e, _Tp __i, memory_order __s, memory_order __f) noexcept bool compare_exchange_strong (_Tp &amp;__e, _Tp __i, memory_order __s, memory_order __f) volatile noexcept bool compare_exchange_weak (_Tp &amp;__e, _Tp __i, memory_order __m=memory_order_seq_cst) noexcept bool compare_exchange_weak (_Tp &amp;__e, _Tp __i, memory_order __m=memory_order_seq_cst) volatile noexcept bool compare_exchange_weak (_Tp &amp;__e, _Tp __i, memory_order __s, memory_order __f) noexcept bool compare_exchange_weak (_Tp &amp;__e, _Tp __i, memory_order __s, memory_order __f) volatile noexcept _Tp exchange (_Tp __i, memory_order __m=memory_order_seq_cst) noexcept _Tp exchange (_Tp __i, memory_order __m=memory_order_seq_cst) volatile noexcept bool is_lock_free () const noexcept bool is_lock_free () const volatile noexcept _Tp load (memory_order __m=memory_order_seq_cst) const noexcept _Tp load (memory_order __m=memory_order_seq_cst) const volatile noexcept operator _Tp () const noexcept operator _Tp () const volatile noexcept _Tp operator= (_Tp __i) noexcept _Tp operator= (_Tp __i) volatile noexcept atomic &amp; operator= (const atomic &amp;) volatile =delete atomic &amp; operator= (const atomic &amp;)=delete void store (_Tp __i, memory_order __m=memory_order_seq_cst) noexcept void store (_Tp __i, memory_order __m=memory_order_seq_cst) volatile noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool is_always_lock_free</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::atomic&lt; _Tp &gt;&quot;Generic atomic type, primary class template.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type to be made atomic, must be trivially copyable.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
