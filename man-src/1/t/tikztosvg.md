---

title: "tikztosvg(1)"
name: "tikztosvg"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tikztosvg/"
description: "tikztosvg – Render TikZ diagrams to SVG."
---

<p>tikztosvg – Render TikZ diagrams to SVG.</p> <h2>SYNOPSIS</h2>
<pre><code>tikztosvg [OPTION]... INPUT_PATH</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-tikztosvg/">tikztosvg</a>(1) command renders TikZ diagrams to SVG.</p>
<p>If <i>INPUT_PATH</i> is set to <i>-</i> the input will be read from stdin.</p> <h2>OPTIONS</h2>
<p><b>-o, --output</b>=<i>OUTPUT_PATH</i></p>
<p>Write output to file <i>OUTPUT_PATH</i>. If set to <i>-</i> the output will be written to stdout. Defaults to the base name of the input file suffixed with the <i>.svg</i> extension. The file is resolved relative to the working directory.</p>
<p><b>-p, --package</b>=+<i>PACKAGE</i></p>
<p>Include <i>\usepackage{PACKAGE}</i> when rendering the diagram. The tikz, tikz-cd, pgfplots, amsmath and amssymb packages are always included by default.</p>
<p><b>-l, --library</b>=+_LIBRARY</p>
<p>Include <i>\usetikzlibrary{LIBRARY}</i> when rendering the diagram.</p>
<p><b>-q, --quiet</b></p>
<p>Silence application log messages and script warnings.</p>
<p><b>--lualatex</b></p>
<p>Use LuaTeX as the TeX engine. LuaTeX is already the default, so this option doesn’t really do much.</p>
<p><b>--xelatex</b></p>
<p>Use XeTeX as the TeX engine.</p>
<p><b>--pdflatex</b></p>
<p>Use pdfTeX as the TeX engine.</p>
<p><b>-h, --help</b></p>
<p>Print a help message.</p>
<p><b>-v, --version</b></p>
<p>Prints version information.</p> <h2>ENVIRONMENT</h2>
<p><b>tikztosvg</b> requires XeTeX and pdf2svg to be installed. Make sure any additional LaTeX packages are installed before using them in a diagram.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error).</p>
<p><b>[n]</b></p>
<p>Failure (document processing failure).</p> <h2>AUTHORS</h2>
<p><b>tikztosvg</b> was written by Pablo <i></i> &lt;pablo-escobar@riseup.net&gt;.</p>
<p><b>pdf2svg</b> was written by David Barton <i></i> &lt;davebarton@cityinthesky.co.uk&gt; and Matthew Flaschen <i></i> &lt;matthew.flaschen@gatech.edu&gt;.</p> <h2>RESOURCES</h2>
<p>Git source repository on sourcehut</p>
<p><i></i> &lt;https://git.sr.ht/~pablo-pie/tikztosvg&gt;</p>
<p>Bug tracker</p>
<p><i></i> &lt;https://todo.sr.ht/~pablo-pie/tikztosvg&gt;</p>
<p>CTAN package</p>
<p><i></i> &lt;https://www.ctan.org/pkg/tikztosvg&gt;</p>
<p>TeXLive</p>
<p><i></i> &lt;https://tug.org/texlive/&gt;</p>
<p>LuaTeX</p>
<p><i></i> &lt;http://luatex.org/&gt;</p>
<p>XeTeX</p>
<p><i></i> &lt;http://xetex.sourceforge.net/&gt;</p>
<p><b>pdfTeX</b> <i></i> &lt;https://www.tug.org/applications/pdftex/&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Pablo. Free use of this software is granted under the terms of the GPL-3.0 License.</p>
