---
title: "shtmlview(1)"
name: "shtmlview"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtmlview/"
description: "shtmlview – Basic HTML and Markdown viewer application"
---

<p>shtmlview – Basic HTML and Markdown viewer application</p> <h2>SYNOPSIS</h2>
<p>shtmlview</p><p>shtmlview --help</p><p>shtmlview --version</p><p>shtmlview --render text</p><p>shtmlview --render -</p><p>shtmlview filename</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The application described by this document, <b>shtmlview</b>, is a simple viewer for HTML files. Further supported are documents written in <i>Markdown</i>, <i>doctools</i>, or <i>mkdoc</i> format, if various supporting packages are available. See section <b>Beyond HTML</b>.</p> <h3>COMMAND LINE</h3>
<dl> 
<dt><b>shtmlview</b></dt> 
 
<dt><b>shtmlview</b> <b>--help</b></dt> 
<dd>Prints usage information to standard error.</dd> 
<dt><b>shtmlview</b> <b>--version</b></dt> 
<dd>Prints the application version to standard output.</dd> 
<dt><b>shtmlview</b> <b>--render</b> <i>text</i></dt> 
<dd>Displays the provided text in a viewer window. Treats the text as Markdown except if it starts with a recognized HTML tag. In that case it assumes and renders as HTML.</dd> 
<dt><b>shtmlview</b> <b>--render</b> <b>-</b></dt> 
<dd>As before, except it reads the text to render from standard input.</dd> 
<dt><b>shtmlview</b> <i>filename</i></dt> 
<dd>Reads and renders the named file in a viewer widget.</dd>
</dl> <h2>BEYOND HTML</h2>
<p>Documents in any other format than HTML require the presence of various supporting packages to enable the application to display them.</p>
<dl> 
<dt>Markdown</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>Markdown</b></dd>
</dl> <dl> 
<dt>doctools</dt> 

</dl> <ul> <li><b>shtmlview::doctools</b></li> <li><b>dtplite</b></li>
</ul> <dl> 
<dt>mkdoc</dt> 

</dl> <ul> <li><b>shtmlview::mkdoc</b></li> <li><b>mkdoc::mkdoc</b></li>
</ul> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the application it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>shtmlview</i> of the <i>Tklib Trackers</i> [https://core.tcl-lang.org/tklib/ticket]. Please also report any ideas for enhancements you may have for either application and/or documentation.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>shtmlview</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>doctools, html, markdown, mkdoc, viewer</p> <h2>CATEGORY</h2>
<p>Document display</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c)
</pre>
