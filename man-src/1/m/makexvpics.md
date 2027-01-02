---
title: "makexvpics(1)"
name: "makexvpics"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makexvpics/"
description: "makexvpics – create xv-compatible thumbnails"
---

<p>makexvpics – create xv-compatible thumbnails</p> <h2>SYNOPSIS</h2>
<pre><code>makexvpics [ -fhRv ] picture_file_or_dir [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Makexvpics creates/updates xv/zgv/Gimp-compatible thumbnails for picture files such as GIFs, JPEGs, etc. It may be useful if you want a non-interactive way of keeping such files up to date.</p>
<p>The formats currently supported are GIF, JPEG, PNG, PBM/PGM/PPM, mrf, BMP, TGA, and PCX.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-f</i></dt> 
<dd>force thumbnails to be updated. Ordinarily they're only updated if no thumbnail exists or if the picture file is newer.</dd> 
<dt><i>-h</i></dt> 
<dd>give usage help.</dd> 
<dt><i>-R</i></dt> 
<dd>recurse into subdirectories.</dd> 
<dt><i>-v</i></dt> 
<dd>be verbose - echo names (or rather, `basename's) of files which are being updated.</dd>
</dl> <h2>BUGS</h2>
<p>It's pretty slow.</p> <h2>AUTHOR</h2>
<p>Russell Marks (rus@forfree.at).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xv/">xv</a></b>(1), <b>zgv</b>(1)</p>
