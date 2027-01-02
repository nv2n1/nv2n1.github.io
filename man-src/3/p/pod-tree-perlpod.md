---
title: "Pod::Tree::PerlPod(3)"
name: "pod-tree-perlpod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perlpod/"
description: "Pod::Tree::PerlPod – translate Perl PODs to HTML"
---

<p>Pod::Tree::PerlPod – translate Perl PODs to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map = Pod::Tree::PerlMap-&gt;new;
  $perl_pod = Pod::Tree::PerlPod-&gt;new( $perl_dir, $HTML_dir, $perl_map, %opts );
  $perl_pod-&gt;scan;
  $perl_pod-&gt;index;
  $perl_pod-&gt;translate;
  
  $top = $perl_pod-&gt;get_top_entry;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlPod&quot; translates Perl PODs to HTML. It does a recursive subdirectory search through <i></i><i>$perl_dir</i><i></i> to find PODs.</p>
<p>&quot;Pod::Tree::PerlPod&quot; generates a top-level index of all the PODs that it finds, and writes it to <i>HTML_dir</i>&quot;/pod.html&quot;.</p>
<p>&quot;Pod::Tree::PerlPod&quot; generates and uses an index of the PODs that it finds to construct HTML links. Other modules can also use this index.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_pod</i><i></i> = &quot;new&quot; &quot;Pod::Tree::PerlPod&quot; <i></i><i>$perl_dir</i><i></i>, <i></i><i>$HTML_dir</i><i></i>, <i></i><i>$perl_map</i><i></i>, <i></i><i>%options</i><i></i></dt> 
<dd>Creates and returns a new &quot;Pod::Tree::PerlPod&quot; object. <p><i></i><i>$perl_dir</i><i></i> is the root of the Perl source tree.</p> <p><i></i><i>$HTML_dir</i><i></i> is the directory where HTML files will be written.</p> <p><i></i><i>$perl_map</i><i></i> maps POD names to URLs.</p> <p><i></i><i>%options</i><i></i> are passed through to &quot;Pod::Tree::HTML&quot;.</p> </dd> 
<dt><i></i><i>$perl_pod</i><i></i>-&gt;&quot;scan&quot;;</dt> 
<dd>Does a recursive subdirectory search through <i></i><i>$perl_dir</i><i></i> to locate PODs. Each POD that is located is entered into <i></i><i>$perl_map</i><i></i>.</dd> 
<dt><i></i><i>$perl_pod</i><i></i>-&gt;&quot;index&quot;</dt> 
<dd>Generates a top-level index of all the PODs. The index is written to <i>HTML_dir</i>&quot;/pod.html&quot;.</dd> 
<dt><i></i><i>$perl_pod</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Translates each POD found by &quot;scan&quot; to HTML. The HTML pages are written to <i>HTML_dir</i>, in a subdirectory hierarchy that mirrors the the Perl source distribution.</dd> 
<dt><i></i><i>$perl_pod</i><i></i>-&gt;&quot;get_top_entry&quot;</dt> 
<dd>Returns a hash reference of the form  <pre>  { URL         =&gt; $URL,
    description =&gt; $description }
    </pre> <p>&quot;Pod::Tree::PerlTop&quot; uses this to build a top-level index of all the Perl PODs.</p> </dd>
</dl> <h2>LINKING</h2>
<p>&quot;Pod::Tree::PerlPod&quot; indexes PODs by the base name of the POD file. To link to <i>perlsub.pod</i>, write</p>

<pre>    L&lt;perlsub&gt;
</pre> <h2>REQUIRES</h2>
<pre>    5.005;
    File::Find;
    HTML::Stream;
    IO::File;
    Pod::Tree::HTML;
    Pod::Tree::PerlUtil;
</pre> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>&quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlMap&quot;,</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
