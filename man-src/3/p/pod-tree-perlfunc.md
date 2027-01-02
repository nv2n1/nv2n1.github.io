---
title: "Pod::Tree::PerlFunc(3)"
name: "pod-tree-perlfunc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perlfunc/"
description: "Pod::Tree::PerlFunc – translate perlfunc.pod to HTML"
---

<p>Pod::Tree::PerlFunc – translate perlfunc.pod to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map  = Pod::Tree::PerlMap-&gt;new;
  $perl_func = Pod::Tree::PerlFunc-&gt;new($perl_dir, $HTML_dir, $perl_map, %opts);
  $perl_func-&gt;scan;
  $perl_func-&gt;index;
  $perl_func-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlFunc&quot; translates <i>perlfunc.pod</i> to HTML. It creates a separate HTML page for each function description in <i>perlfunc.pod</i>. The pages for the individual descriptions are named after the function and written to a <i>func/</i> subdirectory. <i>perlfunc.html</i> is generated as an index to all the pages in <i>func/</i>.</p>
<p>&quot;Pod::Tree::PerlFunc&quot; generates and uses an index of the functions that it finds in <i>perlfunc.pod</i> to construct HTML links. Other modules can also use this index.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_func</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlFunc&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlFunc&quot; object. <p><i></i><i>$perl_dir</i><i></i> is the root of the Perl source tree.</p> <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps function names to URLs.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> </dd> 
<dt><i></i><i>$perl_func</i><i></i>-&gt;&quot;scan&quot;</dt> 
<dd>Reads <i>perlfunc.pod</i> and identifies all the functions in it. Each function that is identified is entered into <i></i><i>$perl_map</i><i></i>.</dd> 
<dt><i></i><i>$perl_func</i><i></i>-&gt;&quot;index&quot;</dt> 
<dd>Generates a top-level index of all the functions. The index is written to <i>HTML_dir</i>&quot;/pod/perlfunc.html&quot;.</dd> 
<dt><i></i><i>$perl_func</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates each function found by &quot;scan&quot; to HTML. The HTML pages are written to <i>HTML_dir</i>&quot;/pod/func/&quot;.</dd>
</dl> <h2>LINKING</h2>
<p>&quot;Pod::Tree::PerlFunc&quot; indexes every &quot;=item&quot; paragraph in <i>perlfunc.html</i>. To link, for example, to the &quot;abs&quot; function, write</p>

<pre>    L&lt;func/abs&gt;
</pre> <h2>REQUIRES</h2>
<pre>    5.005;
    Pod::Tree;
    Pod::Tree::HTML;
    Pod::Tree::PerlUtil;
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;,</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
