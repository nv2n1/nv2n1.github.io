---
title: "stdexperimentalrangesindirectlycopyable(3)"
name: "stdexperimentalrangesindirectlycopyable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalrangesindirectlycopyable/"
description: "std::experimental::ranges::IndirectlyCopyable - std::experimental::ranges::IndirectlyCopyable"
---

std::experimental::ranges::IndirectlyCopyable - std::experimental::ranges::IndirectlyCopyable

<h2>Synopsis</h2>

<pre><code>Defined in header &lt;experimental/ranges/iterator&gt;
template &lt; class In, class Out &gt;
concept bool IndirectlyCopyable =                        (ranges TS)
Readable&lt;In&gt; &amp;&amp; Writable&lt;Out, ranges::reference_t&lt;In&gt;&gt;;
</code></pre> 
&nbsp;This section is incomplete 
&nbsp;Reason: add description and extra caveats 
