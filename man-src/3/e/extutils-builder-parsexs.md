---
title: "ExtUtils::Builder::ParseXS(3)"
name: "extutils-builder-parsexs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-parsexs/"
description: "ExtUtils::Builder::ParseXS – Essential functions for implementing XS in a Plan"
---

<p>ExtUtils::Builder::ParseXS – Essential functions for implementing XS in a Plan</p> <h2>VERSION</h2>
<p>version 0.037</p> <h2>SYNOPSIS</h2>
<pre><code> $planner-&gt;load_extension("ExtUtils::Builder::ParseXS");
 $planner-&gt;parse_xs("foo.xs", "foo.c");</code></pre><h2>DESCRIPTION</h2>
<p>This module implements several helper methods used in implementing XS.</p>
<p>It takes one optional argument &quot;config&quot;, which should be an &quot;ExtUtils::Config&quot; compatible object. If your $planner has a &quot;config&quot; delegate, that will be used as default value.</p> <h3>DELEGATES</h3>
<p><i>parse_xs($source, </i><i>$destination</i><i>, </i><i>%options</i><i>)</i></p>
<p>This will parse the XS file $source and write the resulting C file to $destination.</p>
<ul> <li>mkdir <p>If set this will mkdir the base of the target before running the parse.</p> </li> <li>dependencies <p>This lists additional dependencies that will be added to the target.</p> </li> <li>typemap <p>The name of the typemap file. Defaults to &quot;typemap&quot; if that file exists.</p> </li> <li>hiertype <p>Allow hierarchical types (with double colons) such as used in C++.</p> </li>
</ul>
<p><i>c_file_for_xs($filename, </i><i>$dir</i><i> = dirname($filename))</i></p>
<p>This returns the path to the C file for a certain XS file. <b>Deprecated</b>.</p>
<p><i>module_for_xs($filename)</i></p>
<p>This returns the module corresponding to a specific XS files. <b>Deprecated</b>.</p>
<p><i>extension_filename($module_name)</i></p>
<p>This will return the path for the loadable object of an extension for $module. <b>Deprecated</b>.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
