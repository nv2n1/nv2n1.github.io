---
title: "lowdown(3)"
name: "lowdown"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown/"
description: "lowdown – simple markdown translator library"
---

<p><code>lowdown</code> – simple markdown translator library</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;</code></pre><p>struct lowdown_meta struct lowdown_node struct lowdown_opts</p><h2>DESCRIPTION</h2>
<p>This library parses lowdown(5) into various output formats.</p>
<p>The library consists first of a high-level interface consisting of lowdown_buf(3), lowdown_buf_diff(3), lowdown_file(3), and lowdown_file_diff(3).</p>
<p>The high-level functions interface with low-level functions that perform parsing and formatting. These consist of lowdown_doc_new(3), lowdown_doc_parse(3), and lowdown_doc_free(3) for parsing lowdown(5) documents into an abstract syntax tree.</p>
<p>The front-end functions for freeing, allocation, and rendering are as follows.</p>
<ul> <li>HTML5: <ul> <li>lowdown_html_free(3)</li> <li>lowdown_html_new(3)</li> <li>lowdown_html_rndr(3)</li> </ul> </li> <li>gemini: <ul> <li>lowdown_gemini_free(3)</li> <li>lowdown_gemini_new(3)</li> <li>lowdown_gemini_rndr(3)</li> </ul> </li> <li>LaTeX: <ul> <li>lowdown_latex_free(3)</li> <li>lowdown_latex_new(3)</li> <li>lowdown_latex_rndr(3)</li> </ul> </li> <li>OpenDocument: <ul> <li>lowdown_odt_free(3)</li> <li>lowdown_odt_new(3)</li> <li>lowdown_odt_rndr(3)</li> </ul> </li> <li>roff: <ul> <li>lowdown_roff_free(3)</li> <li>lowdown_roff_new(3)</li> <li>lowdown_roff_rndr(3)</li> </ul> </li> <li>UTF-8 ANSI terminal: <ul> <li>lowdown_term_free(3)</li> <li>lowdown_term_new(3)</li> <li>lowdown_term_rndr(3)</li> </ul> </li> <li>debugging: <ul> <li>lowdown_tree_rndr(3)</li> </ul> </li>
</ul>
<p>To compile and link, use <a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1):</p> <pre>% cc `pkg-config --cflags lowdown` -c -o sample.o sample.c
% cc -o sample sample.o `pkg-config --libs lowdown`</pre> <h3>Pledge Promises</h3>
<p>The <code>lowdown</code> library is built to operate in security-sensitive environments, such as those using pledge(2) on OpenBSD. The only promise required is <var>stdio</var> for lowdown_file_diff(3) and lowdown_file(3): both require access to the stream for reading input.</p> <h2>TYPES</h2>
<p>All <code>lowdown</code> functions use one or more of the following structures.</p>
<p>The main structure for configuring parsing and output is <var>struct lowdown_opts</var>. It has the following fields:</p>
<dl> 
<dt><var>enum lowdown_type type</var></dt> 
<dd>The output medium:  <dl> 
<dt><code>LOWDOWN_HTML</code></dt> 
<dd>HTML5</dd> 
<dt><code>LOWDOWN_LATEX</code></dt> 
<dd>LaTeX</dd> 
<dt><code>LOWDOWN_MAN</code></dt> 
<dd>roff <code>-m</code><var>an</var> macros</dd> 
<dt><code>LOWDOWN_MDOC</code></dt> 
<dd>roff <code>-m</code><var>doc</var> macros</dd> 
<dt><code>LOWDOWN_FODT</code></dt> 
<dd>“flat” OpenDocument</dd> 
<dt><code>LOWDOWN_TERM</code></dt> 
<dd>ANSI-compatible UTF-8 terminal output</dd> 
<dt><code>LOWDOWN_GEMINI</code></dt> 
<dd>Gemini “gemtext” format</dd> 
<dt><code>LOWDOWN_MS</code></dt> 
<dd>roff <code>-m</code><var>s</var> macros</dd> 
<dt><code>LOWDOWN_TREE</code></dt> 
<dd>syntax tree (debugging)</dd> </dl> </dd> 
<dt><var>unsigned int feat</var></dt> 
<dd>Parse-time features. This bit-field may have the following bits OR'd:  <dl> 
<dt><code>LOWDOWN_ATTRS</code></dt> 
<dd>Parse PHP extra link, header, and image attributes.</dd> 
<dt><code>LOWDOWN_AUTOLINK</code></dt> 
<dd>Parse <code>http</code>, <code>https</code>, <code>ftp</code>, <code>mailto</code>, and relative links or link fragments.</dd> 
<dt><code>LOWDOWN_CALLOUTS</code></dt> 
<dd>Parse MDN/GFM callouts (“admonitions”).</dd> 
<dt><code>LOWDOWN_COMMONMARK</code></dt> 
<dd>Tighten input parsing to the CommonMark specification. This also uses the first ordered list value instead of starting all lists at one. This feature is <i>experimental</i> and <i>incomplete</i>.</dd> 
<dt><code>LOWDOWN_DEFLIST</code></dt> 
<dd>Parse PHP extra definition lists. This is currently constrained to single-key lists.</dd> 
<dt><code>LOWDOWN_FENCED</code></dt> 
<dd>Parse GFM fenced (language-specific) code blocks.</dd> 
<dt><code>LOWDOWN_FOOTNOTES</code></dt> 
<dd>Parse MMD style footnotes. This only supports the referenced footnote style, not the “inline” style.</dd> 
<dt><code>LOWDOWN_HILITE</code></dt> 
<dd>Parse highlit sequences. This are disabled by default because it may be erroneously interpreted as section headers.</dd> 
<dt><code>LOWDOWN_IMG_EXT</code></dt> 
<dd>Deprecated. Use <code>LOWDOWN_ATTRS</code> instead.</dd> 
<dt><code>LOWDOWN_MANTITLE</code></dt> 
<dd>Recognise manpage titles in Pandoc metadata title lines. Only applicable if <code>LOWDOWN_METADATA</code> is also provided. Manpages titles must begin with a non-empty title followed by an open parenthesis, digit or “n”, optional letters after, then a closing parenthesis. This may be optionally followed by a source and, if a vertical bar is detected, the content after as the volume. These are passed to the renderers as the <code>title</code>, <code>volume</code>, and optionally <code>source</code> and <code>volume</code> metadata key-value pairs. The original title is not recoverable.</dd> 
<dt><code>LOWDOWN_MATH</code></dt> 
<dd>Parse mathematics equations.</dd> 
<dt><code>LOWDOWN_METADATA</code></dt> 
<dd>Parse in-document metadata.</dd> 
<dt><code>LOWDOWN_NOCODEIND</code></dt> 
<dd>Do not parse indented content as code blocks.</dd> 
<dt><code>LOWDOWN_NOINTEM</code></dt> 
<dd>Do not parse emphasis within words.</dd> 
<dt><code>LOWDOWN_STRIKE</code></dt> 
<dd>Parse strikethrough sequences.</dd> 
<dt><code>LOWDOWN_SUPER</code></dt> 
<dd>Parse super-scripts. This accepts foo^bar^ GFM super-scripts.</dd> 
<dt><code>LOWDOWN_SUPER_SHORT</code></dt> 
<dd>If <code>LOWDOWN_SUPER</code> is enabled, instead of the GFM style, accept the “short” form of superscript. This accepts foo^bar, which puts the parts following the caret until whitespace in superscripts; or foo^(bar), which puts only the parts in parenthesis.</dd> 
<dt><code>LOWDOWN_TABLES</code></dt> 
<dd>Parse GFM tables.</dd> 
<dt><code>LOWDOWN_TASKLIST</code></dt> 
<dd>Parse GFM task list items.</dd> </dl> </dd> 
<dt><var>unsigned int oflags</var></dt> 
<dd>Output-time features. Bit values are specific to the <var>type</var> and are not guaranteed to be globally unique. <p>For all types:</p>  <dl> 
<dt><code>LOWDOWN_NOLINK</code></dt> 
<dd>Where possible, don't show links at all. Applies to images and regular links: autolinks are still shown. This may be combined with <code>LOWDOWN_SHORTLINK</code> to also shorten autolinks. Only applies to <code>LOWDOWN_MAN</code>, <code>LOWDOWN_MS</code>, and <code>LOWDOWN_TERM</code>.</dd> 
<dt><code>LOWDOWN_NORELLINK</code></dt> 
<dd>Like <code>LOWDOWN_NOLINK</code>, but only for relative links.</dd> 
<dt><code>LOWDOWN_SHORTLINK</code></dt> 
<dd>Where possible, render link URLs in short form. Applies to images, autolinks, and regular links. This may be combined with <code>LOWDOWN_NOLINK</code> to only show shortened autolinks. Only applies to <code>LOWDOWN_MAN</code>, <code>LOWDOWN_MS</code>, and <code>LOWDOWN_TERM</code>.</dd> 
<dt><code>LOWDOWN_SKIP_HTML</code></dt> 
<dd>Do not render in-document HTML at all. Text within HTML elements remains. Applies to <code>LOWDOWN_HTML</code>, <code>LOWDOWN_FODT</code>, <code>LOWDOWN_LATEX</code>, <code>LOWDOWN_MAN</code>, and <code>LOWDOWN_MS</code>.</dd> 
<dt><code>LOWDOWN_SMARTY</code></dt> 
<dd>Don't use smart typography formatting.</dd> 
<dt><code>LOWDOWN_STANDALONE</code></dt> 
<dd>Emit a full document instead of a document fragment. This envelope is largely populated from metadata if <code>LOWDOWN_METADATA</code> was provided as an option or as given in <var>meta</var> or <var>metaovr</var>.</dd> </dl> <p>For <code>LOWDOWN_HTML</code>:</p>  <dl> 
<dt><code>LOWDOWN_HTML_CALLOUT_MDN</code>, <code>LOWDOWN_HTML_CALLOUT_GFM</code></dt> 
<dd>Output MDN and/or GFM-style callout syntax.</dd> 
<dt><code>LOWDOWN_HTML_ESCAPE</code></dt> 
<dd>If <code>LOWDOWN_SKIP_HTML</code> has not been set, escapes in-document HTML so that it is rendered as opaque text.</dd> 
<dt><code>LOWDOWN_HTML_HARD_WRAP</code></dt> 
<dd>Retain line-breaks within paragraphs.</dd> 
<dt><code>LOWDOWN_HTML_HEAD_IDS</code></dt> 
<dd>Have an identifier written with each header element consisting of an HTML-escaped version of the header contents.</dd> 
<dt><code>LOWDOWN_HTML_NUM_ENT</code></dt> 
<dd>Convert, when possible, HTML entities to their numeric form. If not set, the entities are used as given in the input.</dd> 
<dt><code>LOWDOWN_HTML_OWASP</code></dt> 
<dd>When escaping text, be extra paranoid in following the OWASP suggestions for which characters to escape.</dd> 
<dt><code>LOWDOWN_HTML_TITLEBLOCK</code></dt> 
<dd>Output a Pandoc-style title block. This is a <code>&lt;header id=&quot;title-block-header&quot;&gt;</code> element right after the opening <code>&lt;body&gt;</code> containing elements for specified title, author(s), and date. These are <code>&lt;h1&gt;</code> and <code>&lt;p&gt;</code> elements, respectively, with classes set to what's being output (title, etc.). At least one of these must be specified for the title block to be output.</dd> </dl> <p>For <code>LOWDOWN_GEMINI</code>, there are several flags for controlling link placement. By default, links (images, autolinks, and links) are queued when specified in-line then emitted in a block sequence after the nearest block node. (See ABSTRACT SYNTAX TREE.)</p>  <dl> 
<dt><code>LOWDOWN_GEMINI_LINK_END</code></dt> 
<dd>Emit the queue of links at the end of the document instead of after the nearest block node.</dd> 
<dt><code>LOWDOWN_GEMINI_LINK_IN</code></dt> 
<dd>Render all links within the flow of text. This will cause breakage when nested links, such as images within links, links in blockquotes, etc. It should not be used unless in carefully crafted documents.</dd> 
<dt><code>LOWDOWN_GEMINI_LINK_NOREF</code></dt> 
<dd>Do not format link labels. Takes precedence over <code>LOWDOWN_GEMINI_LINK_ROMAN</code>.</dd> 
<dt><code>LOWDOWN_GEMINI_LINK_ROMAN</code></dt> 
<dd>When formatting link labels, use lower-case Roman numerals instead of the default lowercase hexavigesimal (i.e., “a”, “b”, ..., “aa”, “ab”, ...).</dd> 
<dt><code>LOWDOWN_GEMINI_METADATA</code></dt> 
<dd>Print metadata as the canonicalised key followed by a colon then the value, each on one line (newlines replaced by spaces). The metadata block is terminated by a double newline. If there is no metadata, this does nothing.</dd> </dl> <p>There may only be one of <code>LOWDOWN_GEMINI_LINK_END</code> or <code>LOWDOWN_GEMINI_LINK_IN</code>. If both are specified, the latter is unset.</p> <p>For <code>LOWDOWN_FODT</code>, there are no specific flags.</p> <p>For <code>LOWDOWN_LATEX</code>:</p>  <dl> 
<dt><code>LOWDOWN_LATEX_NUMBERED</code></dt> 
<dd>Use the default numbering scheme for sections, subsections, etc. If not specified, these are inhibited.</dd> </dl> <p>For <code>LOWDOWN_MAN</code>, <code>LOWDOWN_MDOC</code>, and <code>LOWDOWN_MS</code>:</p>  <dl> 
<dt><code>LOWDOWN_ROFF_GROFF</code></dt> 
<dd>Use GNU extensions (i.e., for <a href="/docs/linux/man/1-groff/">groff</a>(1)) when rendering output. The groff arguments must include <code>-m</code><var>pdfmark</var> for formatting links with <code>LOWDOWN_MAN</code> or <code>-m</code><var>spdf</var> instead of <code>-m</code><var>s</var> for <code>LOWDOWN_MS</code>. Applies to the <code>LOWDOWN_MAN</code> and <code>LOWDOWN_MS</code> output types.</dd> 
<dt><code>LOWDOWN_ROFF_NUMBERED</code></dt> 
<dd>Use numbered sections if <code>LOWDOWON_ROFF_GROFF</code> is not specified. Only applies to the <code>LOWDOWN_MS</code> output type.</dd> 
<dt><code>LOWDOWN_ROFF_MANPAGE</code></dt> 
<dd>For <code>LOWDOWN_MAN</code> and <code>LOWDOWN_MDOC</code>, re-format the <code>NAME</code>, <code>SYNOPSIS</code> and <code>SEE ALSO</code> sections to conform to the proper macros for those sections. Also interpret font spans in other sections to be manpage-specific, such as command flags and arguments (when in a command manual section) or variables and functions (a function manual section).</dd> 
<dt><code>LOWDOWN_ROFF_ENDNOTES</code></dt> 
<dd>For <code>LOWDOWN_MS</code>, use endnotes instead of footnotes.</dd> </dl> <p>For <code>LOWDOWN_TERM</code>:</p>  <dl> 
<dt><code>LOWDOWN_TERM_ALL_META</code></dt> 
<dd>If <code>LOWDOWN_STANDALONE</code> is specified, output all metadata instead of just the title, author, and date.</dd> 
<dt><code>LOWDOWN_TERM_NOANSI</code></dt> 
<dd>Don't apply ANSI style codes at all. This implies <code>LOWDOWN_TERM_NOCOLOUR</code>.</dd> 
<dt><code>LOWDOWN_TERM_NOCOLOUR</code></dt> 
<dd>Don't apply ANSI colour codes. This will still show underline, bold, etc. This should not be used in difference mode, as the output will make no sense.</dd> </dl> </dd> 
<dt><var>size_t maxdepth</var></dt> 
<dd>The maximum parse depth before the parser exits. Most documents will have a parse depth in the single digits.</dd> 
<dt><var>struct lowdown_opts_nroff nroff</var></dt> 
<dd>If <var>type</var> is <code>LOWDOWN_MAN</code>, <code>LOWDOWN_MDOC</code>, or <code>LOWDOWN_MS</code>, this contains constant-width font variants: <var>const char *cr</var> for roman constant-width, <var>const char *cb</var> for bold, <var>const char *ci</var> for italic, and <var>const char *cbi</var> for bold-italic. If any of these are <code>NULL</code>, they default to their constant-width variants.</dd> 
<dt><var>struct lowdown_opts_odt odt</var></dt> 
<dd>If <var>type</var> is <code>LOWDOWN_FODT</code>, this contains <var>const char *sty</var>, which is either <code>NULL</code> or the OpenDocument styles used when creating standalone documents. If <code>NULL</code>, the default styles are used.</dd> 
<dt><var>struct lowdown_opts_term term</var></dt> 
<dd>If <var>type</var> is <code>LOWDOWN_TERM</code>, this contains <var>size_t cols</var>, the non-zero number of columns in the terminal; <var>size_t width</var>, the requested content width or zero for auto; <var>size_t hmargin</var>, left-margin width; <var>size_t hpadding</var>, left-padding width eating into <var>width</var>; <var>size_t vmargin</var>, the vertical margin in lines; and <var>int centre</var> if the content should be centred (<var>hmargin</var> is ignored).</dd> 
<dt><var>char **meta</var></dt> 
<dd>An array of metadata key-value pairs or <code>NULL</code>. Each pair must appear as if provided on one line (or multiple lines) of the input, including the terminating newline character. If not consisting of a valid pair (e.g., no newline, no colon), then it is ignored. When processed, these values are overridden by those in the document (if <code>LOWDOWN_METADATA</code> is specified) or by those in <var>metaovr</var>.</dd> 
<dt><var>size_t metasz</var></dt> 
<dd>Number of pairs in <var>metaovr</var>.</dd> 
<dt><var>char **metaovr</var></dt> 
<dd>See <var>meta</var>. The difference is that <var>metaovr</var> is applied after <var>meta</var> and in-document metadata, so it overrides prior values.</dd> 
<dt><var>size_t metaovrsz</var></dt> 
<dd>Number of pairs in <var>metaovr</var>.</dd> 
<dt><var>const char *templ</var></dt> 
<dd>If <code>LOWDOWN_STANDALONE</code> is specified, this is set to the external template file or <code>NULL</code> to use internal templating. This is only valid for output media supporting external templates; otherwise, it may be ignored.</dd>
</dl>
<p>Parsed metadata is held in key-value <var>struct lowdown_meta</var> pairs, or collectively as <var>struct lowdown_metaq</var>, if <code>LOWDOWN_METADATA</code> is set in <var>feat</var>. The former structure consists of the following fields:</p>
<dl> 
<dt><var>char *key</var></dt> 
<dd>The metadata key in its canonical form: lowercase alphanumerics, hyphen, and underscore. Whitespace is removed and other characters replaced by a question mark.</dd> 
<dt><var>char *value</var></dt> 
<dd>The metadata value. This may be an empty string.</dd>
</dl>
<p>The abstract syntax tree is encoded in <var>struct lowdown_node</var>, which consists of the following.</p>
<dl> 
<dt><var>enum lowdown_rndrt type</var></dt> 
<dd>The node type, using HTML5 output as an illustration:  <dl> 
<dt><code>LOWDOWN_BLOCKCODE</code></dt> 
<dd>A block-level snippet of code described by <code>&lt;pre&gt;&lt;code&gt;</code>.</dd> 
<dt><code>LOWDOWN_BLOCKHTML</code></dt> 
<dd>A block-level snippet of HTML. This is simply opaque HTML content.</dd> 
<dt><code>LOWDOWN_BLOCKQUOTE</code></dt> 
<dd>A block-level quotation described by <code>&lt;blockquote&gt;</code>.</dd> 
<dt><code>LOWDOWN_CODESPAN</code></dt> 
<dd>An inline-level snippet of code described by <code>&lt;code&gt;</code>.</dd> 
<dt><code>LOWDOWN_DEFINITION</code></dt> 
<dd>A definition list described by <code>&lt;dl&gt;</code>.</dd> 
<dt><code>LOWDOWN_DEFINITION_DATA</code></dt> 
<dd>Definition data described by <code>&lt;dd&gt;</code>.</dd> 
<dt><code>LOWDOWN_DEFINITION_TITLE</code></dt> 
<dd>Definition title described by <code>&lt;dt&gt;</code>.</dd> 
<dt><code>LOWDOWN_DOC_HEADER</code></dt> 
<dd>Container for metadata described by <code>&lt;head&gt;</code>.</dd> 
<dt><code>LOWDOWN_DOUBLE_EMPHASIS</code></dt> 
<dd>Bold (or otherwise notable) content described by <code>&lt;strong&gt;</code>.</dd> 
<dt><code>LOWDOWN_EMPHASIS</code></dt> 
<dd>Italic (or otherwise notable) content described by <code>&lt;em&gt;</code>.</dd> 
<dt><code>LOWDOWN_ENTITY</code></dt> 
<dd>Named or numeric HTML entity.</dd> 
<dt><code>LOWDOWN_FOOTNOTE</code></dt> 
<dd>Footnote content.</dd> 
<dt><code>LOWDOWN_HEADER</code></dt> 
<dd>A block-level header described by one of <code>&lt;h1&gt;</code> through <code>&lt;h6&gt;</code>.</dd> 
<dt><code>LOWDOWN_HIGHLIGHT</code></dt> 
<dd>Marked test described by <code>&lt;mark&gt;</code>.</dd> 
<dt><code>LOWDOWN_HRULE</code></dt> 
<dd>A horizontal line described by <code>&lt;hr&gt;</code>.</dd> 
<dt><code>LOWDOWN_IMAGE</code></dt> 
<dd>An image described by <code>&lt;img&gt;</code>.</dd> 
<dt><code>LOWDOWN_LINEBREAK</code></dt> 
<dd>A hard line-break within a block context described by <code>&lt;br&gt;</code>.</dd> 
<dt><code>LOWDOWN_LINK</code></dt> 
<dd>A link to external media described by <code>&lt;a&gt;</code>. Links may contain limited child markup, but not nested links.</dd> 
<dt><code>LOWDOWN_LINK_AUTO</code></dt> 
<dd>Like <code>LOWDOWN_LINK</code>, except inferred from text content.</dd> 
<dt><code>LOWDOWN_LIST</code></dt> 
<dd>A list enclosure described by <code>&lt;ul&gt;</code> or <code>&lt;ol&gt;</code>.</dd> 
<dt><code>LOWDOWN_LISTITEM</code></dt> 
<dd>A list item described by <code>&lt;li&gt;</code>.</dd> 
<dt><code>LOWDOWN_MATH_BLOCK</code></dt> 
<dd>A snippet of mathematical text in LaTeX format described within <code>\[xx\]</code> or <code>\(xx\)</code>. This is usually (in HTML) externally handled by a JavaScript renderer.</dd> 
<dt><code>LOWDOWN_META</code></dt> 
<dd>Meta-data keys and values. These are described by elements in <code>&lt;head&gt;</code>.</dd> 
<dt><code>LOWDOWN_NORMAL_TEXT</code></dt> 
<dd>Normal text content.</dd> 
<dt><code>LOWDOWN_PARAGRAPH</code></dt> 
<dd>A block-level paragraph described by <code>&lt;p&gt;</code>.</dd> 
<dt><code>LOWDOWN_RAW_HTML</code></dt> 
<dd>An inline of raw HTML. (Only if configured during parse.)</dd> 
<dt><code>LOWDOWN_ROOT</code></dt> 
<dd>The root of the document. This is always the topmost node, and the only node where the <var>parent</var> field is <code>NULL</code>.</dd> 
<dt><code>LOWDOWN_STRIKETHROUGH</code></dt> 
<dd>Content struck through. Described by <code>&lt;del&gt;</code>.</dd> 
<dt><code>LOWDOWN_SUBSCRIPT</code>, <code>LOWDOWN_SUPERSCRIPT</code></dt> 
<dd>A subscript or superscript described by <code>&lt;sub&gt;</code> or <code>&lt;sup&gt;</code>, respectively.</dd> 
<dt><code>LOWDOWN_TABLE_BLOCK</code></dt> 
<dd>A table block described by <code>&lt;table&gt;</code>.</dd> 
<dt><code>LOWDOWN_TABLE_BODY</code></dt> 
<dd>A table body section described by <code>&lt;tbody&gt;</code>.</dd> 
<dt><code>LOWDOWN_TABLE_CELL</code></dt> 
<dd>A table cell described by <code>&lt;td&gt;</code>, or <code>&lt;th&gt;</code> if in the header.</dd> 
<dt><code>LOWDOWN_TABLE_HEADER</code></dt> 
<dd>A table header section described by <code>&lt;thead&gt;</code>.</dd> 
<dt><code>LOWDOWN_TABLE_ROW</code></dt> 
<dd>A table row described by <code>&lt;tr&gt;</code>.</dd> 
<dt><code>LOWDOWN_TRIPLE_EMPHASIS</code></dt> 
<dd>Combination of <code>LOWDOWN_EMPHASIS</code> and <code>LOWDOWN_DOUBLE_EMPHASIS</code>.</dd> </dl> </dd> 
<dt><var>size_t id</var></dt> 
<dd>An identifier unique within the document. This can be used as a table index since the number is assigned from a monotonically increasing point during the parse.</dd> 
<dt><var>struct lowdown_node *parent</var></dt> 
<dd>The parent of the node, or <code>NULL</code> at the root.</dd> 
<dt><var>enum lowdown_chng chng</var></dt> 
<dd>Change tracking: whether this node was inserted (<code>LOWDOWN_CHNG_INSERT</code>), deleted (<code>LOWDOWN_CHNG_DELETE</code>), or neither (<code>LOWDOWN_CHNG_NONE</code>).</dd> 
<dt><var>struct lowdown_nodeq children</var></dt> 
<dd>A possibly-empty list of child nodes.</dd> 
<dt><var>&lt;anon union&gt;</var></dt> 
<dd>An anonymous union of type-specific structures.  <dl> 
<dt><var>rndr_autolink</var></dt> 
<dd>For <code>LOWDOWN_LINK_AUTO</code>, the link address as <var>link</var> and the link type <var>type</var>, which may be one of <code>HALINK_EMAIL</code> for e-mail links and <code>HALINK_NORMAL</code> otherwise. Any buffer may be empty-sized.</dd> 
<dt><var>rndr_blockcode</var></dt> 
<dd>For <code>LOWDOWN_BLOCKCODE</code>, the opaque <var>text</var> of the block and the optional <var>lang</var> of the code language.</dd> 
<dt><var>rndr_blockhtml</var></dt> 
<dd>For <code>LOWDOWN_BLOCKHTML</code>, the opaque HTML <var>text</var>.</dd> 
<dt><var>rndr_codespan</var></dt> 
<dd>The opaque <var>text</var> of the contents.</dd> 
<dt><var>rndr_definition</var></dt> 
<dd>For <code>LOWDOWN_DEFINITION</code>, containing <var>flags</var> that may be <code>HLIST_FL_BLOCK</code> if the definition list should be interpreted as containing block nodes.</dd> 
<dt><var>rndr_entity</var></dt> 
<dd>For <code>LOWDOWN_ENTITY</code>, the entity <var>text</var>.</dd> 
<dt><var>rndr_header</var></dt> 
<dd>For <code>LOWDOWN_HEADER</code>, the <var>level</var> of the header starting at zero (this value is relative to the metadata base header level, defaulting to one), optional space-separated class list <var>attr_cls</var>, and optional single identifier <var>attr_id</var>.</dd> 
<dt><var>rndr_image</var></dt> 
<dd>For <code>LOWDOWN_IMAGE</code>, the image address <var>link</var>, the image title <var>title</var>, dimensions NxN (width by height) in <var>dims</var>, and alternate text <var>alt</var>. CSS in-line style for width and height may be given in <var>attr_width</var> and/or <var>attr_height</var>, and a space-separated list of classes may be in <var>attr_cls</var> and a single identifier may be in <var>attr_id</var>.</dd> 
<dt><var>rndr_link</var></dt> 
<dd>Like <var>rndr_autolink</var>, but without a type and further defining an optional link title <var>title</var>, optional space-separated class list <var>attr_cls</var>, and optional single identifier <var>attr_id</var>.</dd> 
<dt><var>rndr_list</var></dt> 
<dd>For <code>LOWDOWN_LIST</code>, consists of a bitfield <var>flags</var> that may be set to <code>HLIST_FL_ORDERED</code> for an ordered list and <code>HLIST_FL_UNORDERED</code> for an unordered one. If <code>HLIST_FL_BLOCK</code> is set, the list should be output as if items were separate blocks. The <var>start</var> value for <code>HLIST_FL_ORDERED</code> is the starting list item position, which is one by default and never zero. The <var>items</var> is the number of list items.</dd> 
<dt><var>rndr_listitem</var></dt> 
<dd>For <code>LOWDOWN_LISTITEM</code>, consists of a bitfield <var>flags</var> that may be set to <code>HLIST_FL_ORDERED</code> for an ordered list, <code>HLIST_FL_UNORDERED</code> for an unordered list, <code>HLIST_FL_DEF</code> for definition list data, <code>HLIST_FL_CHECKED</code> or <code>HLIST_FL_UNCHECKED</code> for an unordered “task” list, and/or <code>HLIST_FL_BLOCK</code> for list item output as if containing block nodes. The <code>HLIST_FL_BLOCK</code> should not be used: use the parent list (or definition list) flags for this. The <var>num</var> is the index in a <code>HLIST_FL_ORDERED</code> list. It is monotonically increasing with each item in the list, starting at the <var>start</var> variable given in <var>struct rndr_list</var>.</dd> 
<dt><var>rndr_math</var></dt> 
<dd>For <code>LOWDOWN_MATH</code>, the mode of display in <var>blockmode</var>: if 1, in-line math; if 2, multi-line. The opaque equation, which is assumed to be in LaTeX format, is in the opaque <var>text</var>.</dd> 
<dt><var>rndr_meta</var></dt> 
<dd>Each <code>LOWDOWN_META</code> key-value pair is represented. The keys are lower-case without spaces or non-ASCII characters. If provided, enclosed nodes may consist only of <code>LOWDOWN_NORMAL_TEXT</code> and <code>LOWDOWN_ENTITY</code>.</dd> 
<dt><var>rndr_normal_text</var></dt> 
<dd>The basic <var>text</var> content for <code>LOWDOWN_NORMAL_TEXT</code>. If <var>flags</var> is set to <code>HTEXT_ESCAPED</code>, the text may be escaped for output, but may not be altered by any smart typography or similar (it should be passed as-is).</dd> 
<dt><var>rndr_paragraph</var></dt> 
<dd>For <code>LOWDOWN_PARAGRAPH</code>, species how many <var>lines</var> the paragraph has in the input file and <var>beoln</var>, set to non-zero if the paragraph ends with an empty line instead of a breaking block node.</dd> 
<dt><var>rndr_raw_html</var></dt> 
<dd>For <code>LOWDOWN_RAW_HTML</code>, the opaque HTML <var>text</var>.</dd> 
<dt><var>rndr_table</var></dt> 
<dd>For <code>LOWDOWN_TABLE_BLOCK</code>, the number of <var>columns</var> in each row or header row. The number of columns in <var>rndr_table</var>, <var>rndr_table_header</var>, and <var>rndr_table_cell</var> are the same.</dd> 
<dt><var>rndr_table_cell</var></dt> 
<dd>For <code>LOWDOWN_TABLE_CELL</code>, the current <var>col</var> column number out of <var>columns</var>. See <var>rndr_table_header</var> for a description of the bits in <var>flags</var>. The number of columns in <var>rndr_table</var>, <var>rndr_table_header</var>, and <var>rndr_table_cell</var> are the same.</dd> 
<dt><var>rndr_table_header</var></dt> 
<dd>For <code>LOWDOWN_TABLE_HEADER</code>, the number of <var>columns</var> in each row and the per-column <var>flags</var>, which may tested for equality against <code>HTBL_FL_ALIGN_LEFT</code>, <code>HTBL_FL_ALIGN_RIGHT</code>, or <code>HTBL_FL_ALIGN_CENTER</code> after being masked with <code>HTBL_FL_ALIGNMASK</code>; or <code>HTBL_FL_HEADER</code>. If no alignment is specified after the mask, the default should be left-aligned. The number of columns in <var>rndr_table</var>, <var>rndr_table_header</var>, and <var>rndr_table_cell</var> are the same.</dd> </dl> </dd>
</dl> <h2>ABSTRACT SYNTAX TREE</h2>
<p>A parsed document is a tree of <var>struct lowdown_node</var> nodes. If a node is “block”, it may contain other block or inline nodes. If “inline,” it may only contain other inline nodes. “Special” nodes are documented below. An additional mark of “void” means that the node will never contain children.</p>

<table> <tr> <td>Node</td> <td>Scope</td> </tr> <tr> <td><code>LOWDOWN_BLOCKCODE</code></td> <td>block, void</td> </tr> <tr> <td><code>LOWDOWN_BLOCKHTML</code></td> <td>block, void</td> </tr> <tr> <td><code>LOWDOWN_BLOCKQUOTE</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_CODESPAN</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_DEFINITION</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_DEFINITION_DATA</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_DEFINITION_TITLE</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_DOC_HEADER</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_DOUBLE_EMPHASIS</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_EMPHASIS</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_ENTITY</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_FOOTNOTE</code></td> <td>block, special</td> </tr> <tr> <td><code>LOWDOWN_HEADER</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_HRULE</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_IMAGE</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_LINEBREAK</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_LINK</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_LINK_AUTO</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_LIST</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_LISTITEM</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_MATH_BLOCK</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_META</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_NORMAL_TEXT</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_PARAGRAPH</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_RAW_HTML</code></td> <td>inline, void</td> </tr> <tr> <td><code>LOWDOWN_ROOT</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_STRIKETHROUGH</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_SUBSCRIPT</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_SUPERSCRIPT</code></td> <td>inline</td> </tr> <tr> <td><code>LOWDOWN_TABLE_BLOCK</code></td> <td>block</td> </tr> <tr> <td><code>LOWDOWN_TABLE_BODY</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_TABLE_CELL</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_TABLE_HEADER</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_TABLE_ROW</code></td> <td>special</td> </tr> <tr> <td><code>LOWDOWN_TRIPLE_EMPHASIS</code></td> <td>inline</td> </tr>
</table>
<p>The general structure of the AST is as follows. Nodes have no order imposed on them unless as noted:</p>

<ul> <li><code>LOWDOWN_ROOT</code> (ordered) <ul> <li><code>LOWDOWN_DOC_HEADER</code> <ul> <li><code>LOWDOWN_META</code> <ul> <li><code>LOWDOWN_ENTITY</code></li> <li><code>LOWDOWN_NORMAL_TEXT</code></li> </ul> </li> </ul> </li> <li>(zero or more block nodes)</li> </ul> </li>
</ul>
<p>Special nodes have specific placement within their parents as follows:</p>
<ul> <li><code>LOWDOWN_DEFINITION</code> (one or more ordered pairs of...) <ul> <li><code>LOWDOWN_DEFINITION_TITLE</code> <ul> <li>(inline nodes)</li> </ul> </li> <li><code>LOWDOWN_DEFINITION_DATA</code> <ul> <li>(block nodes)</li> </ul> </li> </ul> </li> <li><code>LOWDOWN_HEADER</code> <ul> <li>(inline nodes)</li> </ul> </li> <li><code>LOWDOWN_LIST</code> <ul> <li><code>LOWDOWN_LISTITEM</code> <ul> <li>(inline or block nodes, depending)</li> </ul> </li> </ul> </li> <li><code>LOWDOWN_TABLE_BLOCK</code> (ordered) <ul> <li><code>LOWDOWN_TABLE_HEADER</code> (zero or more...) <ul> <li><code>LOWDOWN_TABLE_ROW</code> (one or more...) <ul> <li><code>LOWDOWN_TABLE_CELL</code> <ul> <li>(inline nodes)</li> </ul> </li> </ul> </li> </ul> </li> <li><code>LOWDOWN_TABLE_BODY</code> (zero or more...) <ul> <li><code>LOWDOWN_TABLE_ROW</code> (one or more...) <ul> <li><code>LOWDOWN_TABLE_CELL</code> <ul> <li>(inline nodes)</li> </ul> </li> </ul> </li> </ul> </li> </ul> </li>
</ul>
<p>Lastly, <code>LOWDOWN_FOOTNOTE</code> may appear anywhere in the document and contains block nodes.</p> <h2>SEE ALSO</h2>
<p>lowdown(1), lowdown_buf(3), lowdown_buf_diff(3), lowdown_diff(3), lowdown_doc_free(3), lowdown_doc_new(3), lowdown_doc_parse(3), lowdown_file(3), lowdown_file_diff(3), lowdown_gemini_free(3), lowdown_gemini_new(3), lowdown_gemini_rndr(3), lowdown_html_free(3), lowdown_html_new(3), lowdown_html_rndr(3), lowdown_latex_free(3), lowdown_latex_new(3), lowdown_latex_rndr(3), lowdown_metaq_free(3), lowdown_roff_free(3), lowdown_roff_new(3), lowdown_roff_rndr(3), lowdown_odt_free(3), lowdown_odt_new(3), lowdown_odt_rndr(3), lowdown_term_free(3), lowdown_term_new(3), lowdown_term_rndr(3), lowdown_tree_rndr(3), lowdown(5)</p> <h2>AUTHORS</h2>
<p><code>lowdown</code> was forked from <a href="https://github.com/hoedown/hoedown">hoedown</a> by Kristaps Dzonsons, <a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>. It has been considerably modified since.</p>
