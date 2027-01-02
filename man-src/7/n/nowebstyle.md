---
title: "nowebstyle(7)"
name: "nowebstyle"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nowebstyle/"
description: "nowebstyle – LaTeX package for noweb"
---

<p>nowebstyle – <i>LaTeX</i> package for <i>noweb</i></p> <h2>SYNOPSIS</h2>
<pre><code>\usepackage{noweb}</code></pre><h2>DESCRIPTION</h2>
<p>When <i>noweave</i> generates code for <i>LaTeX</i>, the <b>noweb</b> package is required. In addition to the necessary arcana, it defines a <b>webcode</b> environment in which you can place fragments of code, and in which only backslash and curly braces have their special meanings; all other characters are taken literally. It also defines a <b>noweb</b> pagestyle. Finally, it defines a <b> weboptions{...}</b> command that can be used to tinker with the appearance of the output. Options are separated by commas and include:</p>
<dl> 
<dt><b>margintag</b></dt> 
<dd>Put the sub-page number (tag) of each code-chunk definition in the left margin. (Default)</dd> 
<dt><b>nomargintag</b></dt> 
<dd>Don't use margin tags.</dd> 
<dt><b>shift</b></dt> 
<dd>Shift text to the left so that long code lines won't extend off the right-hand side of the page.</dd> 
<dt><b>smallcode</b></dt> 
<dd>Set code in <i>LaTeX</i> <b>\small</b> font instead of <b> rmalsize.</b> Similar options exist for all the <i>LaTeX</i> size-changing commands.</dd> 
<dt><b>longxref, shortxref, noxref</b></dt> 
<dd>Choose a style for chunk cross-reference. Long style uses small paragraphs after each chunk, as in Knuth. Short style uses symbols on the definition line, as in Hanson. <b>noxref</b> provides no chunk cross-reference. Defaults to <b>shortxref.</b></dd> 
<dt><b>alphasubpage, numsubpage, nosubpage</b></dt> 
<dd>Number chunks by the number of the page on which they appear, followed by an alphabetic (numeric, not used) ``sub-page'' indicator. Defaults to <b>alphasubpage.</b> <b>nosubpage</b> implies <b>nomargintag.</b></dd> 
<dt><b>webnumbering</b></dt> 
<dd>Number chunks consecutively, in <i>WEB</i> style, instead of using sub-page numbers.</dd> 
<dt><b>subscriptidents, nosubscriptidents, hyperidents, nohyperidents</b></dt> 
<dd>Controls subscripting of identifiers in code, including quoted code. Selecting <b>subscriptidents</b> means an identifier appearing in a code chunk (or in quoted code within a documentation chunk) will be subscripted with the chunk number of its definition. <b>hyperidents</b> means such identifiers will be hyperlinked to their definitions, provided of course that a hypertext package like <b>hyperref</b> is loaded. <b>nosubscriptidents</b> and <b>nohyperidents</b> are equivalent, and they turn off such markings. The default is <b>hyperidents.</b></dd> 
<dt><b>subscriptquotedidents, nosubscriptquotedidents, hyperquotedidents, nohyperquotedidents</b></dt> 
<dd>Controls linking of identifiers as above, but applies only to uses of identifiers in quoted code.</dd> 
<dt><b>hideunuseddefs</b></dt> 
<dd>Omit defined but unused identifiers from the local identifier cross-reference (Preston Briggs).</dd> 
<dt><b>noidentxref</b></dt> 
<dd>Omit the local identifier cross-reference which follows each code chunk.</dd> 
<dt><b>externalindex</b></dt> 
<dd>Use an index generated with <i>noindex(1)</i> (q.v.).</dd> 
<dt><b>longchunks</b></dt> 
<dd>When expanding <b> webchunks,</b> show page numbers of definitions and uses of each chunk.</dd> 
<dt><b>english, french, german, portuges, icelandic</b></dt> 
<dd>Write cross-reference information in the language specified. Defaults to <b>english.</b></dd>
</dl> <h2>CONTROL SEQUENCES</h2>
<p>The noweb package describes a gazillion special control sequences. Only a few are listed here.</p>
<p><b>\nextchunklabel{l}</b></p>
<p>Associates label <b>l</b> with the sub-page reference of the next code chunk. Can be used in for concise chunk cross-reference with, e.g., <b>chunk~\subpageref{l}</b>.</p>
<p><b> anchorto{URL}{anchor text}</b></p>
<p>Creates a link to the given URL with the given anchor text. Implemented in <i><a href="/docs/linux/man/1-latex/">latex</a>(1)</i> using footnotes, but <i>sl2h(1)</i> translates this to <b>&lt;a href=URL&gt;anchor text&lt;/a&gt;</b></p>
<p><b> anchorname{name}{anchor text}</b></p>
<p>Creates an anchor point for a hyperlink. Implemented in <i><a href="/docs/linux/man/1-latex/">latex</a>(1)</i> using <b>\label ,</b> but <i>sl2h(1)</i> translates this to <b>&lt;a name=name&gt;anchor text&lt;/a&gt;</b></p>
<p><b>\ifhtml ... \fi</b></p>
<p>Text between <b>\ifhtml</b> and <b>\fi</b> is ignored by <i><a href="/docs/linux/man/1-latex/">latex</a>(1),</i> but <i>sl2h(1)</i> and the <i>l2h</i> noweb filter translate the text into HTML.</p> <h2>COMPATIBILITY</h2>
<p>For compatibility with plain <i>TeX</i>, <i>noweb</i> continues to use the old-style font commands <b>\tt</b> and so on. When used with the KOMA scripts (document classes <b>scrartcl</b>, <b>scrreprt</b>, and <b>scrbook</b>), <i>noweb</i> needs the document-class option <b>enabledeprecatedfontcommands</b>.</p> <h2>SEE ALSO</h2>
<p><i>noweave</i>(1), <i>noweb</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
