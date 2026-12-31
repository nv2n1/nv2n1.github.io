---

title: "dvi2fax(1)"
name: "dvi2fax"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvi2fax/"
description: "dvi2fax – convert a TeX DVI file to G3 fax format"
---

<p>dvi2fax – convert a TeX DVI file to G3 fax format</p> <h2>SYNOPSIS</h2>
<pre><code>dvi2fax [-hi|-lo] file[.dvi] [options for dvips]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvi2fax</b> uses <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) to convert a TeX DVI file to PostScript, then <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) to convert the PostScript to G3 fax file format.</p> <h2>OPTIONS</h2>
<p><b>-hi</b> use high fax resolution (204x196 dpi) (default).</p>
<p><b>-lo</b> use low fax resolution (204x98).</p>
<p><b>dvips</b> options can follow the file name.</p> <h2>EXAMPLE</h2>
<p>Example: dvi2fax foo -l 2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1).</p>
