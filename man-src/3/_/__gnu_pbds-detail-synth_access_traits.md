---
title: "__gnu_pbds::detail::synth_access_traits(3)"
name: "__gnu_pbds-detail-synth_access_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-synth_access_traits/"
description: "__gnu_pbds::detail::synth_access_traits< Type_Traits, Set, _ATraits > – Synthetic element access traits."
---

<p>__gnu_pbds::detail::synth_access_traits&lt; Type_Traits, Set, _ATraits &gt; – Synthetic element access traits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;synth_access_traits.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _ATraits base_type
typedef base_type::const_iterator const_iterator
typedef type_traits::const_reference const_reference
typedef type_traits::key_const_reference key_const_reference
typedef Type_Traits type_traits</code></pre><h3>Public Member Functions</h3><p>synth_access_traits (const base_type &amp;) bool cmp_keys (key_const_reference, key_const_reference) const bool cmp_prefixes (const_iterator, const_iterator, const_iterator, const_iterator, bool compare_after=false) const bool equal_keys (key_const_reference, key_const_reference) const bool equal_prefixes (const_iterator, const_iterator, const_iterator, const_iterator, bool compare_after=true) const</p><h3>Static Public Member Functions</h3><pre><code>static key_const_reference extract_key (const_reference)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Type_Traits, bool Set, typename _ATraits&gt;</h3>
<p>struct __gnu_pbds::detail::synth_access_traits&lt; Type_Traits, Set, _ATraits &gt;&quot;Synthetic element access traits.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
