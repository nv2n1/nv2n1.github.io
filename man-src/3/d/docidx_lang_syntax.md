---
title: "docidx_lang_syntax(3)"
name: "docidx_lang_syntax"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docidx_lang_syntax/"
description: "docidx_lang_syntax – docidx language syntax"
---

<p>docidx_lang_syntax – docidx language syntax</p> <h2>DESCRIPTION</h2>
<p>This document contains the formal specification of the syntax of the docidx markup language, version 1 in Backus-Naur-Form. This document is intended to be a reference, complementing the <i>docidx language command reference</i>. A beginner should read the much more informally written <i>docidx language introduction</i> first before trying to understand either this document or the command reference.</p> <h2>FUNDAMENTALS</h2>
<p>In the broadest terms possible the <i>docidx markup language</i> is like SGML and similar languages. A document written in this language consists primarily of markup commands, with text embedded into it at some places.</p>
<p>Each markup command is a just Tcl command surrounded by a matching pair of <b>[</b> and <b>]</b>. Which commands are available, and their arguments, i.e. syntax is specified in the <i>docidx language command reference</i>.</p>
<p>In this document we specify first the lexeme, and then the syntax, i.e. how we can mix text and markup commands with each other.</p> <h2>LEXICAL DEFINITIONS</h2>
<p>In the syntax rules listed in the next section</p>
<dl> 
<dt>[1]</dt> 
<dd>&lt;TEXT&gt; stands for all text except markup commands.</dd> 
<dt>[2]</dt> 
<dd>Any XXX stands for the markup command [xxx] including its arguments. Each markup command is a Tcl command surrounded by a matching pair of <b>[</b> and <b>]</b>. Inside of these delimiters the usual rules for a Tcl command apply with regard to word quotation, nested commands, continuation lines, etc.</dd> 
<dt>[3]</dt> 
<dd>&lt;WHITE&gt; stands for all text consisting only of spaces, newlines, tabulators and the <b>comment</b> markup command.</dd>
</dl> <h2>SYNTAX</h2>
<p>The rules listed here specify only the syntax of docidx documents. The lexical level of the language was covered in the previous section.</p>
<p>Regarding the syntax of the (E)BNF itself</p>
<dl> 
<dt>[1]</dt> 
<dd>The construct { X } stands for zero or more occurrences of X.</dd> 
<dt>[2]</dt> 
<dd>The construct [ X ] stands for zero or one occurrence of X.</dd>
</dl>
<p>The syntax:</p> <pre>index     = defs
            INDEX_BEGIN
            [ contents ]
            INDEX_END
            { &lt;WHITE&gt; }
defs      = { INCLUDE | VSET | &lt;WHITE&gt; }
contents  = keyword { keyword }
keyword   = defs KEY ref { ref }
ref       = MANPAGE | URL | defs
</pre><p>At last a rule we were unable to capture in the EBNF syntax, as it is about the arguments of the markup commands, something which is not modeled here.</p><dl> 
<dt>[1]</dt> 
<dd>The arguments of all markup commands have to be plain text, and/or text markup commands, i.e. one of</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd><b>lb</b>,</dd> 
<dt>[2]</dt> 
<dd><b>rb</b>, or</dd> 
<dt>[3]</dt> 
<dd><b>vset</b> (1-argument form).</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx_intro, docidx_lang_cmdref, docidx_lang_faq, docidx_lang_intro</p> <h2>KEYWORDS</h2>
<p>docidx commands, docidx language, docidx markup, docidx syntax, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
