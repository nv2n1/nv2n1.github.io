---
title: "destroy_rle_sprite(3)"
name: "destroy_rle_sprite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_rle_sprite/"
description: "destroy_rle_sprite – Destroys an RLE sprite. Allegro game programming library."
---

<p>destroy_rle_sprite – Destroys an RLE sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_rle_sprite(RLE_SPRITE *sprite);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys an RLE sprite structure previously returned by get_rle_sprite(). If you pass a NULL pointer this function won't do anything. Use this once you are done with an RLE sprite to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>get_rle_sprite</b>(3alleg4)</p>
