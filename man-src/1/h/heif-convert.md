---

title: "heif-convert(1)"
name: "heif-convert"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heif-convert/"
description: "heif-dec – decode HEIC/HEIF image"
---

<p>heif-dec – decode HEIC/HEIF image</p> <h2>SYNOPSIS</h2>
<pre><code>heif-dec [-q QUALITY] filename output[.jpg|.png|.y4m]</code></pre><h2>DESCRIPTION</h2>
<p><b>heif-dec</b> Convert HEIC/HEIF image to a different image format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q <i>QUALITY</i></b></dt> 
<dd>Defines quality level between 0 and 100 for the generated output file. Only used for JPEG.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; error while loading, converting or writing image).</p> <h2>NOTES</h2>
<p>The available output formats depend on the libraries that were available at compile time. Supported are JPEG, PNG and Y4M, the file type is determined based on the extension of the output file.</p> <h2>BUGS</h2>
<p>Please reports bugs or issues at https://github.com/strukturag/libheif</p> <h2>AUTHORS</h2>
<p>Joachim Bauch, struktur AG <br/> Dirk Farin, struktur AG</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 struktur AG</p>
