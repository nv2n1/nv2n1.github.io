---
title: "PDF::FromHTML::Template::Container::Font(3)"
name: "pdf-fromhtml-template-container-font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-font/"
description: "PDF::FromHTML::Template::Container::Font – Specify the font used for TEXTBOX nodes"
---

<p>PDF::FromHTML::Template::Container::Font – Specify the font used for TEXTBOX nodes</p> <h2>NODE NAME</h2>
<p>FONT</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<ul> <li>FACE - this is required. It must be a legal font face recognized by PDFLib. (q.v. for more details)</li> <li>H - the point size of the font.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>The font used when rendering a TEXTBOX</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;font face=&quot;Times-Roman&quot; h=&quot;8&quot;&gt;
    ... Children will be rendered in 8-point TimesRoman font ...
  &lt;/font&gt;
</pre>
<p>Please note that not specifying a FONT tag will result in a PDFLib error when the first TEXTBOX attempts to render. Since not all PDF documents involve text, PDF::FromHTML::Template does not require a FONT tag.</p>
<p>(I might require a FONT tag if a TEXTBOX tag exists, but only after the non- standard behavior of FONT is fixed. q.v. the NOTE below.)</p> <h2>NOTE</h2>
<p>For backwards compatibility, a stand-alone FONT tag will be treated as if it is the parent for all nodes until the end of the parent node. This behavior is deprecated and will be removed in a future release.</p>

<pre>  &lt;pagedef&gt;
    ... Children here aren't affected by the FONT tag below ...
    &lt;font face=&quot;Times-Roman&quot; h=&quot;8&quot;/&gt;
    ... Children here _ARE_ affected by the FONT tag above ...
  &lt;/pagedef&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>
