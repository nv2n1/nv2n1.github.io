---
title: "perl2html(1)"
name: "perl2html"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl2html/"
description: "perl2html – generate Perl documentation in HTML"
---

<p>perl2html – generate Perl documentation in HTML</p> <h2>SYNOPSIS</h2>
<pre><code>perl2html [--[no]toc] [--hr level] [--bgcolor #rrggbb] [--text #rrggbb] [--v verbosity] PerlDir HTMLDir</code></pre><h2>DESCRIPTION</h2>
<p><b>perl2html</b> translates Perl documentation to HTML. <i>PerlDir</i> is the root of the Perl source tree. The HTML pages are organized into a directory tree rooted at <i>HTMLDir</i>. A top-level index is written to <i>HTMLDir</i>&quot;/index.html&quot;</p>
<p>In addition to the Perl sources, <b>perl2html</b> searches @INC for module PODs, and $ENV{PATH} for program PODS.</p>
<p>All the HTML pages are created world-readable.</p>
<p><i>Perldir</i> and <i>HTMLDir</i> must be absolute path names.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--&quot;[&quot;no&quot;]&quot;toc&quot;</dt> 
<dd>Includes or omits a table of contents in each page. Default is to include the TOC.</dd> 
<dt>&quot;--hr&quot; <i>level</i></dt> 
<dd>Controls the profusion of horizontal lines in the output, as follows:  <pre>    level   horizontal lines
    0       none
    1       between TOC and body
    2       after each =head1
    3       after each =head1 and =head2
    </pre> <p>Default is level 1.</p> </dd> 
<dt>&quot;--bgcolor&quot; <i>#rrggbb</i></dt> 
<dd>Set the background color to <i>#rrggbb</i>. Default is off-white.</dd> 
<dt>&quot;--text&quot; <i>#rrggbb</i></dt> 
<dd>Set the text color to <i>#rrggbb</i>. Default is black.</dd> 
<dt>&quot;--v&quot; <i>verbosity</i></dt> 
<dd>Verbosity level: 0, 1, 2, 3</dd>
</dl> <h2>REQUIRES</h2>
<p>Perl 5 &quot;Getopt::Long&quot;,</p> <h2>SEE ALSO</h2>
<p>&quot;pods2html&quot;, &quot;Pod::Tree&quot;, &quot;Pod::Tree::HTML&quot;, &quot;Pod::Tree::PerlBin&quot;, &quot;Pod::Tree::PerlDist&quot;, &quot;Pod::Tree::PerlFunc&quot;, &quot;Pod::Tree::PerlLib&quot;, &quot;Pod::Tree::PerlMap&quot;, &quot;Pod::Tree::PerlPod&quot;, &quot;Pod::Tree::PerlTop&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000 by Steven McDougall. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
