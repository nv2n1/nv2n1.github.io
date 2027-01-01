---
title: "Devel::Cover::Report::Html_basic(3)"
name: "devel-cover-report-html_basic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-report-html_basic/"
description: "Devel::Cover::Report::Html_basic – HTML backend for Devel::Cover"
---

<p>Devel::Cover::Report::Html_basic – HTML backend for Devel::Cover</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> cover -report html_basic</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a HTML reporting mechanism for coverage data. It is designed to be called from the &quot;cover&quot; program. It will add syntax highlighting if &quot;PPI::HTML&quot; or &quot;Perl::Tidy&quot; is installed.</p> <h2>OPTIONS</h2>
<p>The following command line options are supported:</p>

<pre> -outputfile  - name of output file              (default coverage.html)
 -restrict    - add restrict to regex form       (default on)
 -noppihtml   - disables PPI::HTML highlighting  (default off)
 -noperltidy  - disables Perl::Tidy highlighting (default off)
</pre> <h2>SEE ALSO</h2>
<pre> Devel::Cover
</pre> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
