---
title: "soldout_renderers(3)"
name: "soldout_renderers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soldout_renderers/"
description: "soldout_renderers, lus_attr_escape, lus_body_escape – various markdown to HTML renderers for soldout"
---

<p><code>soldout_renderers</code>, <code>lus_attr_escape</code>, <code>lus_body_escape</code> – various markdown to HTML renderers for soldout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;renderers.h&gt;
void
lus_attr_escape(struct buf *ob, const char *str, size_t len);
void
lus_body_escape(struct buf *ob, const char *str, size_t len);
extern const struct mkd_renderer mkd_html;
extern const struct mkd_renderer mkd_xhtml;
extern const struct mkd_renderer discount_html;
extern const struct mkd_renderer discount_xhtml;
extern const struct mkd_renderer nat_html;
extern const struct mkd_renderer nat_xhtml;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>lus_attr_escape</code>() and <code>lus_body_escape</code>() functions escape all problematic characters in (X)HTML: ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>&amp;</code>’, ‘<code>&quot;</code>’; and ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>&amp;</code>’ respectively. They accept a string <var>str</var> of the length <var>len</var> and output into <var>ob</var> buffer.</p>
<p>All provided renderers come with two flavors, <var>_html</var> producing HTML code (self-closing tags are rendered like this: &lt;hr&gt;), and <var>_xhtml</var> producing XHTML code (self-closing tags like &lt;hr /&gt;).</p>
<p><var>mkd_html</var> and <var>mkd_xhtml</var> implement standard markdown to (X)HTML translation without any extension.</p>
<p><var>discount_html</var> and <var>discount_xhtml</var> implement on top of the standard markdown some of the extensions found in Discount and PHP-Markdown-like tables. Here is a list of all extensions included in these renderers:</p>
<ul> <li>image size specification, by appending &quot;=(width)x(height)&quot; to the link</li> <li>pseudo-protocols in links: <ul> <li>abbr:description for &lt;abbr title=&quot;description&quot;&gt;...&lt;/abbr&gt;</li> <li>class:name for &lt;span class=&quot;name&quot;&gt;...&lt;/span&gt;</li> <li>id:name for &lt;span id=&quot;name&quot;&gt;...&lt;/span&gt;</li> <li>raw:text for verbatim unprocessed text inclusion</li> </ul> </li> <li>class blocks: blockquotes beginning with %class% will be rendered as a div of the given class(es)</li>
</ul>
<p><var>nat_html</var> and <var>nat_xhtml</var> implement on top of Discount extensions and Natasha's own extensions. Here is a list of these extensions:</p>
<ul> <li>id attribute for headers, using the syntax id#Header text</li> <li>class attribute for paragraphs, by putting class name(s) between parenthesis at the very beginning of the paragraph</li> <li>&lt;ins&gt; and &lt;del&gt; spans, using respectively ++ and -- as delimiters (with emphasis-like restrictions, i.e. an opening delimiter cannot be followed by a whitespace, and a closing delimiter cannot be preceded by a whitespace)</li> <li>plain &lt;span&gt; without attribute, using emphasis-like delimiter |</li>
</ul> <h2>RETURN VALUES</h2>
<p>The <code>lus_attr_escape</code>() and <code>lus_body_escape</code>() functions do not return a value.</p> <h2>SEE ALSO</h2>
<p>soldout(3), soldout_buffer(3), soldout_markdown(3)</p> <h2>AUTHORS</h2>
<p>The <code>soldout</code> library was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
