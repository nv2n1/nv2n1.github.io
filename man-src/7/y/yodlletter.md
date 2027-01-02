---
title: "yodlletter(7)"
name: "yodlletter"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yodlletter/"
description: "yodlletter – Yodl’s `letter’ document type"
---

<p>yodlletter – Yodl’s `letter’ document type</p> <h2>SYNOPSIS</h2>
<pre><code>letter(language)(date)(subject)(opening)(salutation)(author)</code></pre><p>The letter document type was implemented to write LaTeX letters.</p><h2>DESCRIPTION</h2>
<p>The <b>letter</b> document type was specifically implemented to write LaTeX letters, using LaTeX’s <b>brief.cls</b> document class. It is available only for the LaTeX (<b>yodl2latex</b>(1)) converter.</p>
<p>This manual page briefly describes <b>Yodl</b>’s <b>letter</b> document type. This document type is specific enough that it warrants a separate manpage.</p>
<p><b>letter</b> documents do not allow you to use the `standard’ sectioning commands (e.g., <b>sect</b>() and <b>subsect</b>()). You can, however, use macros that are normally used within such sections, such as <b>description</b>(), <b>itemization</b>(), <b>bf</b>() or <b>em</b>().</p>
<p>Several specific macros, to be used in the <i>preamble</i>, are available for the <b>letter</b> document type. They are:</p>
<dl> 
<dt>o</dt> 
<dd><b>AfourEnlarged</b><b>()</b>: Enlarges the usable height of A4 paper by 2 cm.: the top margin is reduced by 2 cm. See also <b>PageEnlarged</b>.</dd> 
<dt>o</dt> 
<dd><b>letteraddenda</b><b>(type)(value)</b>: Adds an addendum at the end of a letter. <i>type</i> should be <i>bijlagen</i> (i.e., <i>appendices</i>), <i>cc</i> or <i>ps</i>. Use nl() within the <i>value</i> section if multiple addenda of a certain <i>type</i> are used.</dd> 
<dt>o</dt> 
<dd><b>letteradmin</b><b>(yourdate)(yourref)</b>: Puts <i>yourletterfrom</i> and <i>yourreference</i> elements in the letter. If left empty, two dashes are inserted.</dd> 
<dt>o</dt> 
<dd><b>letterfootitem</b><b>(name)(value)</b>: Puts a footer at the bottom of letter-pages. Up to three will usually fit. For example, <i></i></dd> 
<dt>o</dt> 
<dd><b>letterreplyto</b><b>(name)(address)(zip city)</b>: Defines the `reply to’ address.</dd> 
<dt>o</dt> 
<dd><b>letterto</b><b>(element)</b>: Adds <i>element</i> as an additional line to the address of the addressee. Use one <b></b> element for each line of the addressee’s address. Up to five lines will usually fit. A sixth line may be squeezed in, if necessary.</dd> 
<dt>o</dt> 
<dd><b>PageEnlarged</b><b>(up)(height)(left)(width)</b>: Enlarges the usable width and height of printed pages: the first line printed on paper is moved up by `up’ units, the usable paper height is enlarged by `height’ units, the left margin is moved to the left by t(left) units, and the usable paper width is enlarged by (width) units. E.g., A4 pages are by default using relatively small text blocks. Instead the pages can be used more efficiently by specifying <b></b>.  </dd>
</dl>
<p>The <b>letter</b>) macro itself requires the following arguments:</p>
<dl> 
<dt>o</dt> 
<dd><b>language</b>: select <i>english</i>, <i>dutch</i>, or another language supported by the <b>babel.sty</b> style;</dd> 
<dt>o</dt> 
<dd><b>date</b>: the letter’s date. Use your own date-convention. The text specified here will be used as the letter’s date;</dd> 
<dt>o</dt> 
<dd><b>subject</b>: a short indication as to why you wrote the letter</dd> 
<dt>o</dt> 
<dd><b>opening</b>: the letter’s opening, e.g., <i>Dear Linus,</i>;</dd> 
<dt>o</dt> 
<dd><b>salutation</b>: the letter’s closing phrase, e.g., <i>Kind</i> <i>regards,</i>;</dd> 
<dt>o</dt> 
<dd><b>author</b>: the name of the letter’s author. <i>nl</i><i>()</i> macros can be used here, but the <b>brief</b> class will also restrict the width of the author-lines by itself.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
