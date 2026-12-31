---
title: "pack_fclose_chunk(3)"
name: "pack_fclose_chunk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fclose_chunk/"
description: "pack_fclose_chunk – Closes a previously opened sub-chunk. Allegro game programming library."
---

<p>pack_fclose_chunk – Closes a previously opened sub-chunk. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
PACKFILE *pack_fclose_chunk(PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Closes a sub-chunk of a file, previously obtained by calling pack_fopen_chunk().</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the parent of the sub-chunk you just closed. Returns NULL if there was some error (eg. you tried to close a PACKFILE which wasn't sub-chunked).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen_chunk</b>(3alleg4)</p>
