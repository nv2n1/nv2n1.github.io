---
title: "heif-thumbnailer(1)"
name: "heif-thumbnailer"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heif-thumbnailer/"
description: "heif-thumbnailer – create thumbnails from HEIC/HEIF files"
---

<p>heif-thumbnailer – create thumbnails from HEIC/HEIF files</p> <h2>SYNOPSIS</h2>
<pre><code>heif-thumbnailer [-s SIZE] filename output</code></pre><h2>DESCRIPTION</h2>
<p><b>heif-thumbnailer</b> Create thumbnail images from HEIC/HEIF files that can be used for example by Nautilus.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s <i>SIZE</i></b></dt> 
<dd>Defines the maximum width and height of the thumbnail to generate. Default is 512 pixel.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; error while loading, converting or writing image).</p> <h2>BUGS</h2>
<p>Please reports bugs or issues at https://github.com/strukturag/libheif</p> <h2>AUTHORS</h2>
<p>Dirk Farin, struktur AG</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 struktur AG</p>
