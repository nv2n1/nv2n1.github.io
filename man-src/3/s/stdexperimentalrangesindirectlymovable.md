---
title: "stdexperimentalrangesindirectlymovable(3)"
name: "stdexperimentalrangesindirectlymovable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalrangesindirectlymovable/"
description: "std::experimental::ranges::IndirectlyMovable - std::experimental::ranges::IndirectlyMovable"
---

std::experimental::ranges::IndirectlyMovable - std::experimental::ranges::IndirectlyMovable

<h2>Synopsis</h2>

<pre><code>Defined in header &lt;experimental/ranges/iterator&gt;
template &lt;class In, class Out&gt;
concept bool IndirectlyMovable =                                (ranges TS)
Readable&lt;In&gt; &amp;&amp; Writable&lt;Out, ranges::rvalue_reference_t&lt;In&gt;&gt;;
</code></pre> 
&nbsp;This section is incomplete 
&nbsp;Reason: add description and extra caveats 
