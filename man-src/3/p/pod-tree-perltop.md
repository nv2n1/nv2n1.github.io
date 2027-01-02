---
title: "Pod::Tree::PerlTop(3)"
name: "pod-tree-perltop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perltop/"
description: "Pod::Tree::PerlTop – generate a top-level index for Perl PODs"
---

<p>Pod::Tree::PerlTop – generate a top-level index for Perl PODs</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map = Pod::Tree::PerlMap-&gt;new;
  $perl_top = Pod::Tree::PerlTop-&gt;new( $perl_dir, $HTML_dir, $perl_map, %opts );
  
  $perl_top-&gt;index(@translators);
  $perl_top-&gt;translate;
  
  $top = $perl_top-&gt;get_top_entry;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlTop&quot; generates a top-level index for Perl PODs.</p>
<p>It also translates <i>perl.pod</i> to <i>perl.html</i> The translator is specially hacked to insert links into the big verbatim paragraph that lists all the other Perl PODs.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_top</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlTop&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlTop&quot; object. <p><i></i><i>$perl_dir</i><i></i> is the root of the Perl source tree.</p> <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps POD names to URLs. &quot;Pod::Tree::PerlTop&quot; uses it to resolve links in the <i>perl.pod</i> page.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> </dd> 
<dt><i></i><i>$perl_top</i><i></i>-&gt;&quot;index&quot;(<i></i><i>@translators</i><i></i>)</dt> 
<dd>Generates a top-level index of all the PODs. The index is written to <i>HTML_dir</i>&quot;/index.html&quot;. <p><i></i><i>@translators</i><i></i> is a list of other &quot;Pod::Tree::Perl*&quot; translator objects. &quot;index&quot; makes a &quot;get_top_entry&quot; call on each of them to obtain URLs and descriptions of the pages that it links to.</p> </dd> 
<dt><i></i><i>$perl_top</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates the <i>perl.pod</i> file to HTML. The HTML page is written to <i>HTML_dir</i>&quot;/pod/perl.html&quot;</dd> 
<dt><i></i><i>$perl_top</i><i></i>-&gt;&quot;get_top_entry&quot;</dt> 
<dd>Returns a hash reference of the form  <pre>  { URL         =&gt; $URL,
    description =&gt; $description }
    </pre> <p>&quot;Pod::Tree::PerlTop&quot; uses this to build a top-level index of all the Perl PODs.</p> </dd>
</dl> <h2>REQUIRES</h2>
<pre>    5.005;
    Pod::Tree::HTML;
    Pod::Tree::PerlUtil;
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;,</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
