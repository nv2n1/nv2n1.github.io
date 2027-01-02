---
title: "csscombine_py3(1)"
name: "csscombine_py3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csscombine_py3/"
description: "csscombine – Utility to combine several stylesheets into one."
---

<p><b>csscombine - Utility to combine several stylesheets into one.</b></p> <h2>SYNOPSIS</h2>
<pre><code>csscombine [options...] path...</code></pre><h2>DESCRIPTION</h2>
<p><b>csscombine may be used to combine several sheets loaded from a main</b> sheet via <b>@import</b> rules. Nested <b>@import</b> rules are resolved since cssutils 0.9.6a1.</p>
<p>The resulting combined sheet (optionally minified) is sent to stdout, info and error messages are handled by the normal cssutils log.</p>
<p><b>csscombine may also be used to change the encoding of the stylesheet if a</b> target encoding is given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, <b>--help</b></b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>-m, <b>--minify</b></b></dt> 
<dd>Saves minified version of combined files, default is false.</dd> 
<dt><b>-s<i> SOURCEENCODING</i>, <b>--sourceencoding</b>=<i>SOURCEENCODING</i></b></dt> 
<dd>Encoding of input, defaulting to &quot;css&quot;. If given, overwrites other encoding information like @charset declarations.</dd> 
<dt><b>-t<i> TARGETENCODING</i>, <b>--targetencoding</b>=<i>TARGETENCODING</i></b></dt> 
<dd>Encoding of output, defaulting to &quot;UTF-8&quot;.</dd> 
<dt><b>-u<i> URL</i>, <b>--url</b>=<i>URL</i></b></dt> 
<dd><i>URL</i> to parse, path... is ignored if <i>URL</i> is given.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>/usr/share/doc/python-cssutils-doc/docs/html/docs/index.html</dt> 

</dl>
