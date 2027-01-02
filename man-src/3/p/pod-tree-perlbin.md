---
title: "Pod::Tree::PerlBin(3)"
name: "pod-tree-perlbin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perlbin/"
description: "Pod::Tree::PerlBin – translate program PODs to HTML"
---

<p>Pod::Tree::PerlBin – translate program PODs to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map = Pod::Tree::PerlMap-&gt;new;
  $perl_bin = Pod::Tree::PerlBin-&gt;new($perl_dir, $HTML_dir, $perl_map, %opts);
  $perl_bin-&gt;scan(@path);
  $perl_bin-&gt;index;
  $perl_bin-&gt;translate;
  $top = $perl_bin-&gt;get_top_entry;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlBin&quot; translates program PODs to HTML.</p>
<p>It searches for programs in a list of directories (typically a PATH), and searches for PODs within the programs. Only text (-T) files are considered.</p>
<p>&quot;Pod::Tree::PerlBin&quot; generates a top-level index of all the program PODs, and writes it to <i>HTML_dir</i>&quot;/bin.html&quot;.</p>
<p>&quot;Pod::Tree::PerlBin&quot; generates and uses an index of the PODs that it finds to construct HTML links. Other modules can also use this index.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_bin</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlBin&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlBin&quot; object. <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps program names to URLs.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> <p>The <i></i><i>$perl_dir</i><i></i> argument is included for consistency with the other &quot;Pod::Tree::Perl*&quot; modules, but is currently unused.</p> </dd> 
<dt><i></i><i>$perl_bin</i><i></i>-&gt;&quot;scan&quot;(<i></i><i>@path</i><i></i>)</dt> 
<dd>Scans all the directories in <i></i><i>@path</i><i></i> for program PODs. Only text (-T) files are considered. The search does not recurse through subdirectories. <p>Each POD that is located is entered into <i></i><i>$perl_map</i><i></i>.</p> </dd> 
<dt><i></i><i>$perl_bin</i><i></i>-&gt;&quot;index&quot;</dt> 
<dd>Generates a top-level index of all the program PODs, and writes it to <i>HTML_dir</i>&quot;/bin.html&quot;.</dd> 
<dt><i></i><i>$perl_bin</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates each program POD found by &quot;scan&quot; to HTML. The HTML pages are written to <i>HTML_dir</i>.</dd> 
<dt><i></i><i>$perl_bin</i><i></i>-&gt;&quot;get_top_entry&quot;</dt> 
<dd>Returns a hash reference of the form  <pre>  { URL         =&gt; $URL,
    description =&gt; $description }
    </pre> <p>&quot;Pod::Tree::PerlTop&quot; uses this to build a top-level index of all the Perl PODs.</p> </dd>
</dl> <h2>LINKING</h2>
<p>&quot;Pod::Tree::PerlBin&quot; expects the second paragraph of the POD to have the form</p>

<pre>    name - description
</pre>
<p>and enters <i>name</i> into <i></i><i>$perl_map</i><i></i>. To link to a program POD from another POD, write</p>

<pre>    L&lt;name&gt;
</pre> <h2>REQUIRES</h2>
<pre>    5.005
    File::Find
    HTML::Stream
    Pod::Tree
    Pod::Tree::HTML
    Pod::Tree::PerlUtil
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;,</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
