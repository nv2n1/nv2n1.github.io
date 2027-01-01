---
title: "mkd-extensions(7)"
name: "mkd-extensions"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mkd-extensions/"
description: "mkd-extensions – Extensions to the Markdown text formatting syntax"
---

<p><code>mkd-extensions</code> – Extensions to the Markdown text formatting syntax</p> <h2>DESCRIPTION</h2>
<p>This version of markdown has been extended in a few ways by extending existing markup, creating new markup from scratch, and borrowing markup from other markup languages.</p> <h3>Image dimensions</h3>
<p>Markdown embedded images have been extended to allow specifying the dimensions of the image by adding a new argument <i>=/height/x/width/</i> to the link description.</p>
<p>The new image syntax is</p>
<pre>	![alt text](image =/height/x/width/ &quot;title&quot;)</pre> <h3>pseudo-protocols</h3>
<p>Five pseudo-protocols have been added to links</p>
<dl> 
<dt><var>id:</var></dt> 
<dd>The <var>alt text</var> is marked up and written to the output, wrapped with <i>&lt;a id=id&gt;</i> and <i>&lt;/a&gt;</i>.</dd> 
<dt><var>class:</var></dt> 
<dd>The <var>alt text</var> is marked up and written to the output, wrapped with <i>&lt;span class=class&gt;</i> and <i>&lt;/span&gt;</i>.</dd> 
<dt><var>raw:</var></dt> 
<dd>The <var>title</var> is written <i>-- with no further processing --</i> to the output. The <var>alt text</var> is discarded.</dd> 
<dt><var>abbr:</var></dt> 
<dd>The <var>alt text</var> is marked up and written to the output, wrapped with <i>&lt;abbr title=abbr&gt;</i> and <i>&lt;/abbr&gt;</i>.</dd> 
<dt><var>lang:</var></dt> 
<dd>The <var>alt text</var> s marked up and written to the output, wrapped with <i>&lt;span lang=lang&gt;</i> and <i>&lt;/span&gt;</i>.</dd>
</dl> <h3>Pandoc headers</h3>
<p>The markdown source document can have a 3-line Pandoc header in the format of</p>
<pre>    % title
    % author(s)
    % date</pre>
<p>which will be made available to the <code>mkd_doc_title</code>(), <code>mkd_doc_author</code>(), and <code>mkd_doc_date</code>() functions.</p> <h3>Definition lists</h3>
<p>A definition list item is defined as</p>
<pre>=tag=
    description</pre>
<p>(that is a <var>=</var>, followed by text, another <var>=</var>, a newline, 4 spaces of intent, and then more text.)</p>
<p>Alternatively, definition list items are defined as</p>
<pre>tag
: description</pre><p>(This is the format that <var>PHP Markdown Extra</var> uses.)</p><h3>embedded stylesheets</h3>
<p>Stylesheets may be defined and modified in a <i>&lt;style&gt;</i> block. A style block is parsed like any other block level html; <i>&lt;style&gt;</i> starting on column 1, raw html (or, in this case, css) following it, and either ending with a <i>&lt;/style&gt;</i> at the end of the line or a <i>&lt;/style&gt;</i> at the beginning of a subsequent line.</p>
<p>Be warned that style blocks work like footnote links -- no matter where you define them they are valid for the entire document.</p> <h3>alpha lists</h3>
<p>Alphabetic lists (like regular numeric lists, but with alphabetic items) are supported. So:</p>
<pre>    a. this
    b. is
    c. an alphabetic
    d. list</pre>
<p>will produce:</p>
<pre>    &lt;ol type=a&gt;
    &lt;li&gt;this&lt;/li&gt;
    &lt;li&gt;is&lt;/li&gt;
    &lt;li&gt;an alphabetic&lt;/li&gt;
    &lt;li&gt;list&lt;/li&gt;
    &lt;/ol&gt;</pre> <h3>tables</h3>
<p><var>PHP Markdown Extra</var> tables are supported; input of the form</p>
<pre>    header|header
    ------|------
     text | text</pre>
<p>will produce:</p>
<pre>    &lt;table&gt;
    &lt;thead&gt;
    &lt;tr&gt;
    &lt;th&gt;header&lt;/th&gt;
    &lt;th&gt;header&lt;/th&gt;
    &lt;/tr&gt;
    &lt;/thead&gt;
    &lt;tbody&gt;
    &lt;tr&gt;
    &lt;td&gt;text&lt;/td&gt;
    &lt;td&gt;text&lt;/td&gt;
    &lt;/tr&gt;
    &lt;/tbody&gt;
    &lt;/table&gt;</pre>
<p>The dashed line can also contain : characters for formatting; if a : is at the start of a column, it tells <code>discount</code> to align the cell contents to the left; if it's at the end, it aligns right, and if there's one at the start and at the end, it centers.</p> <h3>strikethrough</h3>
<p>A strikethrough syntax is supported in much the same way that <var>`</var> is used to define a section of code. If you enclose text with two or more tildes, such as <i>~~erased text~~</i> it will be written as <i>&lt;del&gt;erased text&lt;/del&gt;</i>. Like code sections, you may use as many <var>~</var> as you want, but there must be as many starting tildes as closing tildes.</p> <h3>markdown extra-style footnotes</h3>
<p><var>PHP Markdown Extra</var> footnotes are supported. If a footnote link begins with a <var>^</var>, the first use of that footnote will generate a link down to the bottom of the rendered document, which will contain a numbered footnote with a link back to where the footnote was called.</p> <h2>AUTHOR</h2>
<p>David Parsons http://www.pell.portland.or.us/~orc/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), mkd-callbacks(3), mkd-functions(3), mkd-line(3).</p>
<p>http://daringfireball.net/projects/markdown</p>
<p>http://michelf.com/projects/php-markdown</p>
