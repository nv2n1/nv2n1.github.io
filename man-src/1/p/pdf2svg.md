---
title: "pdf2svg(1)"
name: "pdf2svg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2svg/"
description: "pdf2svg – PDF to SVG convertor"
---

<p>pdf2svg – PDF to SVG convertor</p> <h2>SYNOPSIS</h2>
<pre><code>pdf2svg pdffile svgfile [page number]</code></pre><h2>DESCRIPTION</h2>
<p>pdf2svg is a tiny command-line utility using Cairo and Poppler to convert PDF documents into SVG files. Multi-page PDF can be split up to one SVG per page by passing a file naming specification.</p>
<p>The program does not follow the usual GNU command line syntax.</p>
<p>The first argument is the source PDF file, the second argument is the filename of the output SVG file (or a specification, see below for details).</p> <h2>OPTIONS</h2>
<p>The third parameter is optional and serves as a page selector. If omitted it defaults to the first page of the passed PDF. If passed it must be a valid page label (typically it is a value such as &quot;iii&quot; or &quot;3&quot;).</p> <h3>all</h3>
<p>This special selector causes the program to iterate over all pages in the PDF. Because it cannot save multiple pages into one single SVG the second parameter is expected to contain a sensible file specification:</p>
<p><b>pdf2svg</b> document.pdf output-page%d.svg <i>all</i></p>
<p>The usual format modificators work as well: <i>output-page%02d.svg</i> will give you output-page00.svg, output-page01.svg, etc.</p> <h2>AUTHOR</h2>
<p>pdf2svg was written by David Barton &lt;davebarton@cityinthesky.co.uk&gt; and Matthew Flaschen &lt;matthew.flaschen@gatech.edu&gt;.</p>
<p>This manual page was written by Philipp Kern &lt;pkern@debian.org&gt;, for the Debian project (but may be used by others).</p>
