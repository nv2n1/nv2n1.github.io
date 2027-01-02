---
title: "Pod::Tree::PerlDist(3)"
name: "pod-tree-perldist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perldist/"
description: "Pod::Tree::PerlDist – translate Perl distribution documentation to HTML"
---

<p>Pod::Tree::PerlDist – translate Perl distribution documentation to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map  = Pod::Tree::PerlMap-&gt;new;
  $perl_dist = Pod::Tree::PerlDist-&gt;new( $perl_dir, $HTML_dir, $perl_map, %opts );
  $perl_dist-&gt;scan;
  $perl_dist-&gt;index;
  $perl_dist-&gt;translate;
  $top = $perl_dist-&gt;get_top_entry;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlDist&quot; translates documents in the Perl distribution to HTML. These include <i>Changes</i>, <i>README</i>, and assored other files that appear in the top level of the Perl source tree.</p>
<p>Files that contain PODs are parsed as PODs; files that do not contain PODs are converted to HTML as preformatted text.</p>
<p>&quot;Pod::Tree::PerlDist&quot; generates and uses an index of the files that it finds to construct HTML links. Other modules can also use this index.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_dist</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlDist&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlDist&quot; object. <p><i></i><i>$perl_dir</i><i></i> is the root of the Perl source tree.</p> <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps file names to URLs.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> </dd> 
<dt><i></i><i>$perl_dist</i><i></i>-&gt;&quot;scan&quot;</dt> 
<dd>Scans the top level of the Perl source tree for documentation files. Files that do not generally contain user-level documentation, such as source files, are ignored. The search does not recurse through subdirectories. <p>Each file that is located is entered into <i></i><i>$perl_map</i><i></i>.</p> </dd> 
<dt><i></i><i>$perl_dist</i><i></i>-&gt;&quot;index&quot;</dt> 
<dd>Generates a top-level index of all the distribution documents, and writes it to <i>HTML_dir</i>&quot;/dist.html&quot;.</dd> 
<dt><i></i><i>$perl_dist</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates each distribution document found by &quot;scan&quot; to HTML. The HTML pages are written to <i>HTML_dir</i>.</dd> 
<dt><i></i><i>$perl_dist</i><i></i>-&gt;&quot;get_top_entry&quot;</dt> 
<dd>Returns a hash reference of the form  <pre>  { URL         =&gt; $URL,
    description =&gt; $description }
    </pre> <p>&quot;Pod::Tree::PerlTop&quot; uses this to build a top-level index of all the Perl PODs.</p> </dd>
</dl> <h2>LINKING</h2>
<p>&quot;Pod::Tree::PerlDist&quot; indexes files by their name. To link to a file named <i>README.win32</i> write</p>

<pre>    L&lt;README.win32&gt;
</pre> <h2>REQUIRES</h2>
<pre>    5.005;
    HTML::Stream;
    Pod::Tree;
    Pod::Tree::HTML;
    Pod::Tree::PerlUtil;
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;,</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
