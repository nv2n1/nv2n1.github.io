---
title: "jigsum(1)"
name: "jigsum"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigsum/"
description: "jigsum – List MD5 sums of files in jigdo's bas64-alike format"
---

<p>jigsum – List MD5 sums of files in jigdo's bas64-alike format</p> <h2>SYNOPSIS</h2>
<pre><code>jigsum [files]...</code></pre><h2>DESCRIPTION</h2>
<p>jigsum will read in all the files specified and write the MD5sum of each file to stdout (similarly to the md5sum program), but in the jigdo base64-like format rather than the normal hexadecimal format.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>$ jigsum *.c</dt> 

</dl>
<p>l47z1lSgp8LjDKFbK-JE4g endian.c</p>
<p>14LC5gWctrarRvkobDxRQQ jigdump.c</p>
<p>NBACGqWruP5PAsv_o8Ahyg jigsum.c</p>
<p>qIsPRZQZmUWwim_yeYIQvg md5.c</p>
<p>Im7-9TForecHp6C7bekXUg mkimage.c</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigit</b>(1), <b>jigdump</b>(1) and <b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2019 Steve McIntyre (steve@einval.com)</p>
<p>jigsum may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
