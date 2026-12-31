---

title: "lzss_write(3)"
name: "lzss_write"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lzss_write/"
description: "lzss_write – Compresses data using LZSS. Allegro game programming library."
---

<p>lzss_write – Compresses data using LZSS. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int lzss_write(PACKFILE *file, LZSS_PACK_DATA *dat, int size, unsigned char *buf, int last);</code></pre><h2>DESCRIPTION</h2>
<p>Packs `size' bytes from `buf', using the pack information contained in `dat'. The compressed bytes will be stored in `file'.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or EOF if there was an error.</p>
 <h2>SEE ALSO</h2>
<p><b>create_lzss_pack_data</b>(3alleg4), <b>free_lzss_pack_data</b>(3alleg4)</p>
