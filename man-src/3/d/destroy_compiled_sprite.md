---
title: "destroy_compiled_sprite(3)"
name: "destroy_compiled_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_compiled_sprite/"
description: "destroy_compiled_sprite – Destroys a compiled sprite. Allegro game programming library."
---

<p>destroy_compiled_sprite – Destroys a compiled sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_compiled_sprite(COMPILED_SPRITE *sprite);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a compiled sprite structure previously returned by get_compiled_sprite(). If you pass a NULL pointer this function won't do anything. Use this once you are done with a compiled sprite to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>get_compiled_sprite</b>(3alleg4)</p>
