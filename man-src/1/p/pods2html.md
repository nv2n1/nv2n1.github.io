---
title: "pods2html(1)"
name: "pods2html"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pods2html/"
description: "pods2html – translate a tree of PODs to HTML"
---

<p>pods2html – translate a tree of PODs to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>"pods2html" ["--base" url] ["--css" url] ["--empty"] ["--index" title] ["--module"] ["--"["no"]"toc"] ["--hr" level] ["--bgcolor" #rrggbb] ["--text" #rrggbb] ["--variables" values.pl] PODdir HTMLdir [template [variable=value ...]]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;pods2html&quot; finds all the <i>.pod</i> and <i>.pm</i> files in the directory tree rooted at <i>PODdir</i>. It translates each POD to HTML, and writes it to a parallel directory tree rooted at <i>HTMLdir</i></p>
<p>It makes the HTML files world-readable.</p>
<p>If a <i>template</i> file is provided, then <i>template</i> will be filled in by the &quot;Text::Template&quot; module and written to <i>dest</i>. Here is a minimal template, showing all the variables that are set by &quot;pods2html&quot;.</p>

<pre>  &lt;html&gt;
   &lt;head&gt;
    &lt;base href=&quot;{$base}&quot;&gt;
    &lt;link href=&quot;{$css}&quot; rel=&quot;stylesheet&quot; type=&quot;text/css&quot;&gt;
    &lt;title&gt;{$title}&lt;/title&gt;
   &lt;/head&gt;
   &lt;body bgcolor=&quot;{$bgcolor}&quot; text=&quot;{$text}&quot;&gt;
    {$toc}
    {$body}
   &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>If the &quot;--variables&quot; option is provided, then the file <i>values.pl</i> will be executed with a &quot;do&quot; call before the template is filled in. <i>values.pl</i> may contain arbitrary Perl code. The program fragments in the template are evaulted in the &quot;Pod::Tree::HTML&quot; package. Any variables that <i>values.pl</i> sets in this package will be available to the template.</p>
<p>Additional scalar variables may be set on the command line with the <i>variable</i>=<i>value</i> syntax. Variables set on the command line override variables set in <i>values.pl</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--base&quot; <i>url</i></dt> 
<dd>Specifies a base URL for HTML links.</dd> 
<dt>&quot;--css&quot; <i>url</i></dt> 
<dd>Specifies a Cascanding Style Sheet for the generated HTML pages. Here are example rules for all the different HTML elements that may appear in a POD.  <pre>    a:link { background: #ff8080 }
    body   { background: #f0f0f0 }
    code   { background: #c0ffc0 }
    dd     { background: #ffffe0 }
    dl     { background: #fffff0 }
    dt     { background: #ffffc0 }
    h1     { background: #ffc0c0 }
    h2     { background: #ffe0e0 }
    hr     { background: #ff0000; height: 5px }
    i      { background: #ffc0c0 }
    li     { background: #e0e0e0 }
    ol     { background: #fff0ff }
    p      { background: #f0f0ff }
    pre    { background: #f0fff0 }
    ul     { background: #f0ffff }
    </pre> </dd> 
<dt>&quot;--empty&quot;</dt> 
<dd>Creates HTML files for empty PODs. If this option is not provided, then no HTML file is created for empty PODs.</dd> 
<dt>&quot;--index&quot; <i>title</i></dt> 
<dd>Writes an index of all the HTML files to <i>HTMLDir</i><i>/index.html</i>. <i>title</i> is used as the title of the index page.</dd> 
<dt>&quot;--module&quot;</dt> 
<dd>Ignores files in directories named <i>t/</i> and <i>blib/</i>. Useful for translating PODs in a module development directory.</dd> 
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
<p>&quot;Pod::Tree::HTML&quot;, &quot;HTML::Stream&quot;</p> <h2>BUGS</h2>
<p>The recursion check doesn't work on Win32. This means that the program will enter an infinite recursion if <i>HTMLdir</i> is a subdirectory of <i>PODdir</i>.</p> <h2>SEE ALSO</h2>
<p>&quot;pod2html&quot;, &quot;Pod::Tree::HTML&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, &lt;swmcd@world.std.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2010 by Steven McDougall. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
