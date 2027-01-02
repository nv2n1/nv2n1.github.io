---
title: "mod2html(1)"
name: "mod2html"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mod2html/"
description: "mod2html – translate module PODs to HTML"
---

<p>mod2html – translate module PODs to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>"mod2html" ["--base" url] ["--css" url] ["--index" title] ["--"["no"]"toc"] ["--hr" level] ["--bgcolor" #rrggbb] ["--text" #rrggbb] modDir HTMLdir</code></pre><h2>DESCRIPTION</h2>
<p>&quot;mod2html&quot; locates all the PODs under <i>modDir</i> translates them to HTML, and writes them to a directory tree under <i>HTMLdir</i>.</p>
<p>The directory tree maps the module namespaces.</p>
<p>It makes the HTML files world-readable.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--base&quot; <i>url</i></dt> 
<dd>Translate &quot;L&lt;&gt;&quot; sequences into HTML links relative to <i>url</i>.</dd> 
<dt>&quot;--css&quot; <i>url</i></dt> 
<dd>Specifies a Cascanding Style Sheet for the generated HTML page.</dd> 
<dt>&quot;--index&quot; <i>title</i></dt> 
<dd>Writes an index of all the HTML files to <i>HTMLDir</i><i>/index.html</i>. <i>title</i> is used as the title of the index page.</dd> 
<dt>&quot;--&quot;[&quot;no&quot;]&quot;toc&quot;</dt> 
<dd>Includes or omits the table of contents. Default is to include the TOC.</dd> 
<dt>&quot;--hr&quot; <i>level</i></dt> 
<dd>Controls the profusion of horizontal lines in the output, as follows:  <pre>    level   horizontal lines
    0       none
    1       between TOC and body
    2       after each =head1
    3       after each =head1 and =head2
    </pre> <p>Default is level 1.</p> </dd> 
<dt>&quot;--bgcolor&quot; <i>#rrggbb</i></dt> 
<dd>Set the background color to <i>#rrggbb</i>. Default is white.</dd> 
<dt>&quot;--text&quot; <i>#rrggbb</i></dt> 
<dd>Set the text color to <i>#rrggbb</i>. Default is black.</dd>
</dl> <h2>REQUIRES</h2>
<p>&quot;Pod::Tree::HTML&quot;</p> <h2>SEE ALSO</h2>
<p>&quot;pod2html&quot;, &quot;pods2html&quot;, &quot;Pod::Tree::HTML&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, &lt;swmcd@world.std.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 by Steven McDougall. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
