---

title: "fc-cat(1)"
name: "fc-cat"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-cat/"
description: "fc-cat – read font information cache files"
---

<p>fc-cat – read font information cache files</p> <h2>SYNOPSIS</h2>
<pre><code>fc-cat [ -rvVh ] [ --recurse ] [
    --verbose ] [ --version ] [ --help ]
  
   [ fonts-cache-%version%-files |
    dirs ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-cat</b> reads the font information from cache files or related to font directories and emits it in ASCII form.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-r --recurse </b></dt> 
<dd>Recurse into subdirectories.</dd> 
<dt><b>-v --verbose </b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fc-cache/">fc-cache</a></b>(1) <b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1) <b><a href="/docs/linux/man/1-fc-match/">fc-match</a></b>(1) <b><a href="/docs/linux/man/1-fc-pattern/">fc-pattern</a></b>(1) <b><a href="/docs/linux/man/1-fc-query/">fc-query</a></b>(1) <b><a href="/docs/linux/man/1-fc-scan/">fc-scan</a></b>(1)</p>
<p>The fontconfig user's guide &lt;URL:https://fontconfig.pages.freedesktop.org/fontconfig/fontconfig-user.html&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was written by Patrick Lam &lt;plam@mit.edu&gt;.</p>
