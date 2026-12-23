---

title: "texdoc(1)"
name: "texdoc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texdoc/"
description: "texdoc – find & view documentation in TeX Live"
---

<p><b>texdoc</b> - find &amp; view documentation in TeX Live</p> <h2>SYNOPSIS</h2>
<pre><code>texdoc [OPTION]... NAME...
  
  texdoc [OPTION]... ACTION</code></pre><h2>DESCRIPTION</h2>
<p>Try to find appropriate TeX documentation for the specified NAME(s). Alternatively, perform the given ACTION and exit.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b>, <b>--view</b></dt> 
<dd>Use view mode: start a viewer. <b>(default)</b></dd> 
<dt><b>-m</b>, <b>--mixed</b></dt> 
<dd>Use mixed mode (view or list).</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Use list mode: show a list of results.</dd> 
<dt><b>-s</b>, <b>--showall</b></dt> 
<dd>Use showall mode: show also &quot;bad&quot; results.</dd> 
<dt><b>-i</b>, <b>--interact</b></dt> 
<dd>Use interactive menus. <b>(default)</b></dd> 
<dt><b>-I</b>, <b>--nointeract</b></dt> 
<dd>Use plain lists, no interaction required.</dd> 
<dt><b>-M</b>, <b>--machine</b></dt> 
<dd>Machine-readable output for lists (implies -I).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warnings and most error messages.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional information (e.g., viewer command).</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Activate all debug output (equal to &quot;--debug=all&quot;).</dd> 
<dt><b>-d</b> LIST, <b>--debug</b>=LIST</dt> 
<dd>Activate debug output restricted to the categories specified in LIST. <br/> Available categories: <b>config</b>, <b>files</b>, <b>search</b>, <b>docfile</b>, <b>score</b>, <b>texdocs</b>, <b>tlpdb</b>, <b>version</b>, <b>view</b>, and <b>all</b> to activate all of these.</dd> 
<dt><b>-c</b> NAME=VALUE</dt> 
<dd>Set configuration item NAME to VALUE.</dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number.</dd> 
<dt><b>-f</b>, <b>--files</b></dt> 
<dd>Print the list of configuration files used.</dd> 
<dt><b>--just-view</b> FILE</dt> 
<dd>Display FILE, given with full path (no searching).</dd> 
<dt><b>--print-completion</b> SHELL</dt> 
<dd>Print SHELL completion.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be split by colon and used to set viewers:</p>
<dl> 
<dt><b>BROWSER</b>, <b>BROWSER_texdoc</b></dt> 
<dd>Set the command to be used for HTML documents.</dd> 
<dt><b>DVIVIEWER</b>, <b>DVIVIEWER_texdoc</b></dt> 
<dd>Set the command to be used for DVI documents.</dd> 
<dt><b>MDVIEWER</b>, <b>MDVIEWER_texdoc</b></dt> 
<dd>Set the command to be used for Markdown documents.</dd> 
<dt><b>PAGER</b>, <b>PAGER_texdoc</b></dt> 
<dd>Set the command to be used for text documents.</dd> 
<dt><b>PDFVIEWER</b>, <b>PDFVIEWER_texdoc</b></dt> 
<dd>Set the command to be used for PDF documents.</dd> 
<dt><b>PSVIEWER</b>, <b>PSVIEWER_texdoc</b></dt> 
<dd>Set the command to be used for PS documents.</dd>
</dl>
<p>The following environment variables are also used:</p>
<dl> 
<dt><b>LANG</b>, <b>LC_ALL</b>, <b>LANGUAGE</b>, <b>LANGUAGE_texdoc</b></dt> 
<dd>Set the locale, which will influence on the search results.</dd> 
<dt><b>TEXDOCS</b></dt> 
<dd>In addition to the documents included in the TeX Live database, Texdoc also searches documentation under TEXMF trees specified by the kpathsea variable <b>TEXDOCS</b>.</dd>
</dl> <h2>FILES</h2>
<p><b>&lt;texmf&gt;/texdoc/texdoc.cnf</b>, see output of the <b>--files</b> option.</p> <h2>EXIT STATUS</h2>
<p>The <b>texdoc</b> command exists with one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>1</dt> 
<dd>Internal error.</dd> 
<dt>2</dt> 
<dd>Usage error.</dd> 
<dt>3</dt> 
<dd>No documentation found.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to <i>texdoc@tug.org</i>. <br/> Texdoc home page: <i>http://tug.org/texdoc/</i> <br/> Source: <i>https://github.com/TeX-Live/texdoc</i></p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2025 Manuel Pe'gourie'-Gonnard, Takuto Asakura, the TeX Live Team. <br/> License: GNU GPL version 3 or later <i>http://gnu.org/licenses/gpl.html</i>. <br/> This is free software: you are free to change and redistribute it.</p> <h2>SEE ALSO</h2>
<p>The full documentation is maintained as a PDF manual. The command</p>
<div><pre>texdoc texdoc</pre></div>
<p>should give you access to the complete manual.</p>
