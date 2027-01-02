---
title: "podtree2html(1)"
name: "podtree2html"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podtree2html/"
description: "podtree2html – translate a POD to HTML"
---

<p>podtree2html – translate a POD to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>"podtree2html" ["--base" url] ["--css" url] ["--"["no"]"toc"] ["--hr" level] ["--bgcolor" #rrggbb] ["--text" #rrggbb] ["--variables" values.pl] source dest [template] [variable=value ...]]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;podtree2html&quot; reads the POD in file <i>source</i>, translates it to HTML, and writes it to file <i>dest</i>. <i>dest</i> is created world-readable.</p>
<p>If a <i>template</i> file is provided, then <i>template</i> will be filled in by the &quot;Text::Template&quot; module and written to <i>dest</i>. Here is a minimal template, showing all the variables that are set by &quot;podtree2html&quot;.</p>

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
<p>Additional scalar variables may be set on the command line with the <i>variable</i>=<i>value</i> syntax. Do not prefix <i>variable</i> with a &quot;$&quot; sigil. Variables set on the command line override variables set in <i>values.pl</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--base&quot; <i>url</i></dt> 
<dd>Translate &quot;L&lt;&gt;&quot; sequences into HTML links relative to <i>url</i>.</dd> 
<dt>&quot;--css&quot; <i>url</i></dt> 
<dd>Specifies a Cascanding Style Sheet for the generated HTML page. Here are example rules for all the different HTML elements that may appear in a POD.  <pre>    a:link { background: #ff8080 }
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
<dt>&quot;--variables&quot; <i>values.pl</i></dt> 
<dd>Execute the file <i>values.pl</i> with a &quot;do&quot; call before filling in <i>template</i>. <i>values.pl</i> may contain arbitrary Perl code.</dd>
</dl> <h2>REQUIRES</h2>
<p>&quot;Pod::Tree::HTML&quot;</p> <h2>SEE ALSO</h2>
<p>&quot;pods2html&quot;, &quot;Pod::Tree::HTML&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, &lt;swmcd@world.std.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2007 by Steven McDougall. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
