---
title: "soldout_markdown(3)"
name: "soldout_markdown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soldout_markdown/"
description: "soldout_markdown, markdown – parse markdown document"
---

<p><code>soldout_markdown</code>, <code>markdown</code> – parse markdown document</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;markdown.h&gt;
#define MKD_CELL_ALIGN_DEFAULT
#define MKD_CELL_ALIGN_LEFT
#define MKD_CELL_ALIGN_RIGHT
#define MKD_CELL_ALIGN_CENTER
#define MKD_CELL_ALIGN_MASK
#define MKD_CELL_HEAD
#define MKD_LIST_ORDERED
#define MKD_LI_BLOCK
void
markdown(struct buf *ob, struct buf *ib, const struct mkd_renderer *rndr);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>markdown</code>() function parses the input buffer <var>ib</var> and renders it into the output buffer <var>ob</var>; <var>rndr</var> is a pointer to the renderer structure.</p>
<p>Function pointers in <var>struct mkd_renderer</var> can be <code>NULL</code>. A null block-level callback will make the corresponding block disappear from the output, as if the callback was an empty function. A null span-level callback will cause the corresponding element to be treated as normal characters, copied verbatim to the output. Moreover, span-level callbacks return an integer, which tells whether the renderer accepts to render the item (non-zero return value) or whether it should be copied verbatim (zero return value).</p>
<p>The first argument of a renderer function is always the output buffer, where the function is supposed to write its output. The last argument of a renderer function is always a private pointer, which is <var>opaque</var> member of <var>struct mkd_renderer</var>. libsoldout itself never does nothing with this data.</p>
<p><var>emph_chars</var> is a zero-terminated string which contains the set of characters that trigger emphasis. In regular markdown, emphasis is only triggered by ‘<code>_</code>’ and ‘<code>*</code>’, but in some extensions it might be useful to add other characters to this list. The character that triggered the emphasis is then passed to <var>emphasis</var>, <var>double_emphasis</var> and <var>triple_emphasis</var> function callbacks through the parameter <var>c</var>.</p>
<p>The <var>normal_text</var> callback should perform whatever escape is needed to have the output looking like the input data.</p>
<p>libsoldout supports PHP-Markdown-like tables. It uses the following flags: <code>MKD_CELL_ALIGN_DEFAULT</code>, <code>MKD_CELL_ALIGN_LEFT</code>, <code>MKD_CELL_ALIGN_RIGHT</code>, <code>MKD_CELL_ALIGN_CENTER</code>, <code>MKD_CELL_ALIGN_MASK</code>, <code>MKD_CELL_HEAD</code> in these function callbacks: <var>table_cell</var> and <var>table_row</var>.</p>
<p><code>MKD_LIST_ORDERED</code>, <code>MKD_LI_BLOCK</code> are used as flags in these function callbacks: <var>list</var> and <var>listitem</var>.</p> <h3>Types</h3>
<dl> 
<dt><var>enum mkd_autolink</var></dt> 
<dd>type of autolink: <dl> 
<dt>MKDA_NOT_AUTOLINK</dt> 
<dd>used internally when it is not an autolink.</dd> 
<dt>MKDA_NORMAL</dt> 
<dd>normal http/https/ftp link.</dd> 
<dt>MKDA_EXPLICIT_EMAIL</dt> 
<dd>e-mail link with explicit mailto.</dd> 
<dt>MKDA_IMPLICIT_EMAIL</dt> 
<dd>e-mail link without mailto.</dd> </dl> </dd> 
<dt><var>struct mkd_renderer</var></dt> 
<dd>consists of the following fields: <dl> 
<dt>Document level callbacks</dt> 
<dd> <dl> 
<dt><var>prolog</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>void *opaque</var>);</dd> 
<dt><var>epilog</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>void *opaque</var>);</dd> </dl> </dd> </dl> <dl> 
<dt>Block level callbacks (<code>NULL skips the block</code>)</dt> 
<dd> <dl> 
<dt><var>blockcode</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> 
<dt><var>blockquote</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> 
<dt><var>blockhtml</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> 
<dt><var>header</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>int level</var>, <var>void *opaque</var>);</dd> 
<dt><var>hrule</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>void *opaque</var>);</dd> 
<dt><var>list</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>int flags</var>, <var>void *opaque</var>);</dd> 
<dt><var>listitem</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>int flags</var>, <var>void *opaque</var>);</dd> 
<dt><var>paragraph</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> 
<dt><var>table</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *head_row</var>, <var>struct buf *rows</var>, <var>void *opaque</var>);</dd> 
<dt><var>table_cell</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>int flags</var>, <var>void *opaque</var>);</dd> 
<dt><var>table_row</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *cells</var>, <var>int flags</var>, <var>void *opaque</var>);</dd> </dl> </dd> 
<dt>Span level callbacks (<code>NULL or return 0 prints the span verbatim</code>)</dt> 
<dd> <dl> 
<dt><var>autolink</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *link</var>, <var>enum mkd_autolink type</var>, <var>void *opaque</var>);</dd> 
<dt><var>codespan</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> 
<dt><var>emphasis</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>char c</var>, <var>void *opaque</var>);</dd> 
<dt><var>double_emphasis</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>char c</var>, <var>void *opaque</var>);</dd> 
<dt><var>triple_emphasis</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>char c</var>, <var>void *opaque</var>);</dd> 
<dt><var>image</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *link</var>, <var>struct buf *title</var>, <var>struct buf *alt</var>, <var>void *opaque</var>);</dd> 
<dt><var>linebreak</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>void *opaque</var>);</dd> 
<dt><var>link</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *link</var>, <var>struct buf *title</var>, <var>struct buf *content</var>, <var>void *opaque</var>);</dd> 
<dt><var>raw_html_tag</var></dt> 
<dd>a pointer to a <var>int</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *tag</var>, <var>void *opaque</var>);</dd> </dl> </dd> 
<dt>Low level callbacks (<code>NULL copies input directly into the output</code>)</dt> 
<dd> <dl> 
<dt><var>entity</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *entity</var>, <var>void *opaque</var>);</dd> 
<dt><var>normal_text</var></dt> 
<dd>a pointer to a <var>void</var> <code>function</code>(<var>struct buf *ob</var>, <var>struct buf *text</var>, <var>void *opaque</var>);</dd> </dl> </dd> 
<dt>Renderer data</dt> 
<dd> <dl> 
<dt><var>int</var> <var>max_work_stack</var></dt> 
<dd>prevent arbitrary deep recursion.</dd> 
<dt><var>const char *</var> <var>emph_chars</var></dt> 
<dd>chars that trigger emphasis rendering.</dd> 
<dt><var>void *</var> <var>opaque</var></dt> 
<dd>opaque data send to every rendering callback.</dd> </dl> </dd> </dl> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>markdown</code>() function does not return a value.</p> <h2>SEE ALSO</h2>
<p>soldout(3), soldout_buffer(3), soldout_renderers(3)</p> <h2>AUTHORS</h2>
<p>The <code>soldout</code> library was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
