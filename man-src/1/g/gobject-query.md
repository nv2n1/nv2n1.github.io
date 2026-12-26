---

title: "gobject-query(1)"
name: "gobject-query"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gobject-query/"
description: "gobject-query – display a tree of types"
---

<p>gobject-query - display a tree of types</p> <h2>SYNOPSIS</h2>
<pre><code>gobject-query froots [OPTION…]
gobject-query tree [OPTION…]</code></pre><h2>DESCRIPTION</h2>
<p><b>gobject-query</b> is a small utility that draws a tree of types.</p>
<p>It takes a mandatory argument that specifies whether it should iterate over the fundamental types or print a type tree.</p> <h2>COMMANDS</h2>
<p><b>froots</b></p> <p>Iterate over fundamental roots.</p><p><b>tree</b></p> <p>Print type tree.</p><h2>OPTIONS</h2>
<p><b>-r &lt;TYPE&gt;</b></p> <p>Specify the root type.</p><p><b>-n</b></p> <p>Don’t descend type tree.</p><p><b>-b &lt;STRING&gt;</b></p> <p>Specify indent string.</p><p><b>-i &lt;STRING&gt;</b></p> <p>Specify incremental indent string.</p><p><b>-s &lt;NUMBER&gt;</b></p> <p>Specify line spacing.</p><p><b>-h</b>, <b>--help</b></p> <p>Print brief help and exit.</p><p><b>-v</b>, <b>--version</b></p> <p>Print version and exit.</p>
