---
title: "markdown2html(1)"
name: "markdown2html"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown2html/"
description: "mkd2html – convert a markdown document into (X)HTML"
---

<p><code>mkd2html</code> – convert a markdown document into (X)HTML</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkd2html</code></td> <td>[<code>-dHhmnx</code>] [<var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mkd2html</code> utility reads <var>file</var> and generates (X)HTML input from markdown source. If unspecified, <var>file</var> is taken to be standard input.</p>
<p>By default, <code>mkd2html</code> implies <code>-H</code> and <code>-m</code> options.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code>, <code>--discount</code></dt> 
<dd>enable Discount extensions: <ul> <li>image size specification, by appending &quot;=(width)x(height)&quot; to the link</li> <li>pseudo-protocols in links: <ul> <li>abbr:description for &lt;abbr title=&quot;description&quot;&gt;...&lt;/abbr&gt;</li> <li>class:name for &lt;span class=&quot;name&quot;&gt;...&lt;/span&gt;</li> <li>id:name for &lt;span id=&quot;name&quot;&gt;...&lt;/span&gt;</li> <li>raw:text for verbatim unprocessed text inclusion</li> </ul> </li> <li>class blocks: blockquotes beginning with %class% will be rendered as a div of the given class(es)</li> </ul> <p>and PHP-Markdown-like tables.</p> </dd> 
<dt><code>-H</code>, <code>--html</code></dt> 
<dd>output HTML (self-closing tags like: &lt;br&gt;).</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>display help text.</dd> 
<dt><code>-m</code>, <code>--markdown</code></dt> 
<dd>disable all extensions and use strict markdown syntax.</dd> 
<dt><code>-n</code>, <code>--natext</code></dt> 
<dd>enable Discount extensions and Natasha's own extensions: <ul> <li>id attribute for headers, using the syntax id#Header text</li> <li>class attribute for paragraphs, by putting class name(s) between parenthesis at the very beginning of the paragraph</li> <li>&lt;ins&gt; and &lt;del&gt; spans, using respectively ++ and -- as delimiters (with emphasis-like restrictions, i.e. an opening delimiter cannot be followed by a whitespace, and a closing delimiter cannot be preceded by a whitespace)</li> <li>plain &lt;span&gt; without attribute, using emphasis-like delimiter |</li> </ul> </dd> 
<dt><code>-x</code>, <code>--xhtml</code></dt> 
<dd>output XHTML (self-closing tags like: &lt;br /&gt;).</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mkd2html</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mkd2latex(1), mkd2man(1)</p> <h2>AUTHORS</h2>
<p><code>mkd2html</code> was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
