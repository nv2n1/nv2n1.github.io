---
title: "Pod::Tree::PerlLib(3)"
name: "pod-tree-perllib"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perllib/"
description: "Pod::Tree::PerlLib – translate module PODs to HTML"
---

<p>Pod::Tree::PerlLib – translate module PODs to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map = Pod::Tree::PerlMap-&gt;new;
  $perl_lib = Pod::Tree::PerlLib-&gt;new( $perl_dir, $HTML_dir, $perl_map, %opts );
  $perl_lib-&gt;scan(@INC);
  $perl_lib-&gt;index;
  $perl_lib-&gt;translate;
  $top = $perl_lib-&gt;get_top_entry;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlLib&quot; translates module PODs to HTML. It does a recursive subdirectory search through a list of directories (typically @INC) to find PODs.</p>
<p>&quot;Pod::Tree::PerlLib&quot; generates a top-level index of all the PODs that it finds, and writes it to <i>HTML_dir</i>&quot;/lib.html&quot;.</p>
<p>&quot;Pod::Tree::PerlLib&quot; generates and uses an index of the PODs that it finds to construct HTML links. Other modules can also use this index.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_lib</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlLib&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlLib&quot; object. <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps module names to URLs.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> <p>The <i></i><i>$perl_dir</i><i></i> argument is included for consistency with the other &quot;Pod::Tree::Perl*&quot; modules, but is currently unused.</p> </dd> 
<dt><i></i><i>$perl_lib</i><i></i>-&gt;&quot;scan&quot;(<i></i><i>@INC</i><i></i>)</dt> 
<dd>Does a recursive subdirectory search through <i></i><i>@INC</i><i></i> to locate module PODs. Each module that is identified is entered into <i></i><i>$perl_map</i><i></i>.</dd> 
<dt><i></i><i>$perl_lib</i><i></i>-&gt;&quot;index&quot;</dt> 
<dd>Generates a top-level index of all the modules. The index is written to <i>HTML_dir</i>&quot;/lib.html&quot;.</dd> 
<dt><i></i><i>$perl_lib</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates each module POD found by &quot;scan&quot; to HTML. The HTML pages are written to <i>HTML_dir</i>&quot;/lib/&quot;, in a subdirectory hierarchy that maps the module names.</dd> 
<dt><i></i><i>$perl_lib</i><i></i>-&gt;&quot;get_top_entry&quot;</dt> 
<dd>Returns a hash reference of the form  <pre>  { URL         =&gt; $URL,
    description =&gt; $description }
    </pre> <p>&quot;Pod::Tree::PerlTop&quot; uses this to build a top-level index of all the Perl PODs.</p> </dd>
</dl> <h2>LINKING</h2>
<p>&quot;Pod::Tree::PerlLib&quot; expects the second paragraph of the POD to have the form</p>

<pre>    Foo::Bar - description
</pre>
<p>and enters <i>Foo::Bar</i> into <i></i><i>$perl_map</i><i></i>. To link to a module POD, write</p>

<pre>    L&lt;Foo::Bar&gt;
</pre> <h2>REQUIRES</h2>
<pre>    5.005;
    HTML::Stream;
    Pod::Tree;
    Pod::Tree::HTML;
    Pod::Tree::PerlUtil;
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
