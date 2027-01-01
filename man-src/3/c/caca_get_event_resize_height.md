---
title: "caca_get_event_resize_height(3)"
name: "caca_get_event_resize_height"
section: "3"
letter: "c"
url: "/docs/linux/man/3-caca_get_event_resize_height/"
description: "caca_event – Handling of user events."
---

<p>caca_event – Handling of user events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;caca.h&gt;</code></pre><h3>Data Fields</h3><p>enum caca_event_type type union { struct { int x int y int button } mouse struct { int w int h } resize struct { int ch uint32_t utf32 char utf8 [8] } key } data</p><h2>Detailed Description</h2>
<p>This structure is filled by <b>caca_get_event()</b> when an event is received. It is an opaque structure that should only be accessed through caca_event_get_type() and similar functions. The struct members may no longer be directly accessible in future versions.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libcaca from the source code.</p>
