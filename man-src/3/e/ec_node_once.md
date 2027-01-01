---
title: "ec_node_once(3)"
name: "ec_node_once"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_node_once/"
description: "ec_node_once – This node behaves like its child, but prevents it from being parsed more than once."
---

<p>ec_node_once – This node behaves like its child, but prevents it from being parsed more than once.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/node_once.h&gt;
struct ec_node * ec_node_once(
    const char       *id,
    struct ec_node   *child
);</code></pre><h2>DESCRIPTION</h2>
<p>Example:</p>

<pre>many(
  or(
    once(str(&quot;foo&quot;)),
    str(&quot;bar&quot;)))</pre>

<p>Matches: <b>[]</b>, <b>[&quot;foo&quot;, &quot;bar&quot;]</b>, <b>[&quot;bar&quot;, &quot;bar&quot;]</b>, <b>[&quot;foo&quot;, &quot;bar&quot;, &quot;bar&quot;]</b>, ... But not: <b>[&quot;foo&quot;, &quot;foo&quot;]</b>, <b>[&quot;foo&quot;, &quot;bar&quot;, &quot;foo&quot;]</b>, ...</p>
<p>On error, the child is not freed.</p> <h2>SEE ALSO</h2>
<p><i>ec_node_once_set_child</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
