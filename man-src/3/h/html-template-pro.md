---
title: "HTML::Template::Pro(3)"
name: "html-template-pro"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-pro/"
description: "HTML::Template::Pro – Perl/XS module to use HTML Templates from CGI scripts"
---

<p>HTML::Template::Pro – Perl/XS module to use HTML Templates from CGI scripts</p> <h2>SYNOPSIS</h2>
<p>It is moved out and split.</p><p>See "SYNOPSIS" in HTML::Template::SYNTAX for introduction to HTML::Template and syntax of template files.</p><p>See "SYNOPSIS" in HTML::Template::PerlInterface for perl interface of HTML::Template, HTML::Template::Expr and HTML::Template::Pro.</p><h2>DESCRIPTION</h2>
<p>Original HTML::Template is written by Sam Tregar, sam@tregar.com with contributions of many people mentioned there. Their efforts caused HTML::Template to be mature html tempate engine which separate perl code and html design. Yet powerful, HTML::Template is slow, especially if mod_perl isn't available or in case of disk usage and memory limitations.</p>
<p>HTML::Template::Pro is a fast lightweight C/Perl+XS reimplementation of HTML::Template (as of 2.9) and HTML::Template::Expr (as of 0.0.7). It is not intended to be a complete replacement, but to be a fast implementation of HTML::Template if you don't need querying, the extended facility of HTML::Template. Designed for heavy upload, resource limitations, abcence of mod_perl.</p>
<p>HTML::Template::Pro has complete support of filters and HTML::Template::Expr's tag EXPR=&quot;&lt;expression&gt;&quot;, including user-defined functions and construction &lt;TMPL_INCLUDE EXPR=&quot;...&quot;&gt;.</p>
<p>HTML::Template work cycle uses 2 steps. First, it loads and parse template. Then it accepts <b>param()</b> calls until you call <b>output()</b>. <b>output()</b> is its second phase where it produces a page from the parsed tree of template, obtained in the 1st step.</p>
<p>HTML::Template::Pro loads, parse and outputs template on fly, when you call $tmpl-&gt;<b>output()</b>, in one pass. The corresponding code is written in C and glued to Perl using Perl+XS. As a result, comparing to HTML::Template in ordinary calls, it runs 10-25 times faster. Comparing to HTML::Template with all caching enabled under mod_perl, it still 1-3 times faster. At that HTML::Template caching requires considerable amount of memory (per process, shareable, or on disk) to be permanently filled with parsed trees, whereas HTML::Template::Pro don't consumes memory for caches and use <b>mmap()</b> for reading templates on disk.</p>
<p>Introduction to HTML::Template and syntax of template files is described in HTML::Template::SYNTAX. Perl interface of HTML::Template and HTML::Template::Pro is described in HTML::Template::PerlInterface.</p> <h2>SEE ALSO</h2>
<p>HTML::Template::SYNTAX, HTML::Template::PerlInterface.</p>
<p>Progect page is http://html-tmpl-pro.sourceforge.net <br/> (and http://sourceforge.net/projects/html-tmpl-pro)</p>
<p>Original modules are HTML::Template, HTML::Template::Expr. Their progect page is http://html-template.sourceforge.net</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in HTML::Template::PerlInterface</p> <h2>AUTHOR</h2>
<p>I. Vlasenko, &lt;viy@altlinux.org&gt;</p>
<p>with contributions of Bruni Emiliano, &lt;info at ebruni.it&gt; Stanislav Yadykin, &lt;tosick at altlinux.ru&gt; Viacheslav Sheveliov &lt;slavash at aha.ru&gt; Shigeki Morimoto &lt;shigeki.morimoto at mixi.co.jp&gt; Kirill Rebenok &lt;kirill at rebenok.pl&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2021 by I. Yu. Vlasenko. Pieces of code in Pro.pm and documentation of HTML::Template are copyright (C) 2000-2002 Sam Tregar (sam@tregar.com)</p>
<p>The template syntax, interface conventions and a large piece of documentation of HTML::Template::Pro are based on CPAN module HTML::Template by Sam Tregar, sam@tregar.com.</p>
<p>This library is free software; you can redistribute it and/or modify it under either the LGPL2+ or under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
