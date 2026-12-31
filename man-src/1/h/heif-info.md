---

title: "heif-info(1)"
name: "heif-info"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heif-info/"
description: "heif-info – show information on HEIC/HEIF file"
---

<p>heif-info – show information on HEIC/HEIF file</p> <h2>SYNOPSIS</h2>
<pre><code>heif-info [-d|--dump-boxes] [-h|--help] [-v|--version] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>heif-info</b> Show information on HEIC/HEIF file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--dump-boxes</b></dt> 
<dd>Show a low-level dump of all MP4 file boxes.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help. A filename is not required or used.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version information for the tool, library version, and the plugin path. A filename is not required or used.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; error while loading image).</p> <h2>BUGS</h2>
<p>Please reports bugs or issues at https://github.com/strukturag/libheif</p> <h2>AUTHORS</h2>
<p>Dirk Farin, struktur AG</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 struktur AG</p>
