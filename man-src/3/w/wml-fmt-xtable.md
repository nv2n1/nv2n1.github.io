---
title: "wml::fmt::xtable(3)"
name: "wml-fmt-xtable"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-xtable/"
description: "wml::fmt::xtable – HTML tables through Advanced Syntax"
---

<p>wml::fmt::xtable – HTML tables through Advanced Syntax</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::xtable
 &lt;xtable table-options&gt;
   initial text (e.g. &lt;caption&gt; ... &lt;/caption&gt;).
   (X, Y) options for cell (X, Y)
   text for cell (X,Y)...
   ((X,Y)) options for header cell X,Y
   text for header cell (X,Y)...
 &lt;/xtable&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is just a WML wrapper for interfacing the <b>freetable</b>(1) utility which converts its advanced table syntax to plain HTML table markup code. See <b>freetable</b>(1) for more details.</p> <h2>CAVEATS</h2>
<p>An error is reported if &quot;xtable&quot; body contains ePerl code, so the special variable &quot;IPP_NOSYNCLINES&quot; has to be written onto &quot;#include&quot; lines (see <b>wml_p1_ipp</b>(1)), and macros expanded by &quot;mp4h&quot;(1) must not print ePerl code.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3, freetable (PATH)
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>freetable</b>(1), HTML &quot;&lt;table&gt;&quot; tag.</p>
