---
title: "doctools_lang_syntax(3)"
name: "doctools_lang_syntax"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctools_lang_syntax/"
description: "doctools_lang_syntax – doctools language syntax"
---

<p>doctools_lang_syntax – doctools language syntax</p> <h2>DESCRIPTION</h2>
<p>This document contains the formal specification of the syntax of the doctools markup language, version 1 in Backus-Naur-Form. This document is intended to be a reference, complementing the <i>doctools language command reference</i>. A beginner should read the much more informally written <i>doctools language introduction</i> first before trying to understand either this document or the command reference.</p> <h2>FUNDAMENTALS</h2>
<p>In the broadest terms possible the <i>doctools markup language</i> is LaTeX-like, instead of like SGML and similar languages. A document written in this language consists primarily of text, with markup commands embedded into it.</p>
<p>Each markup command is a just Tcl command surrounded by a matching pair of <b>[</b> and <b>]</b>. Which commands are available, and their arguments, i.e. syntax is specified in the <i>doctools language command reference</i>.</p>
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
<p>The rules listed here specify only the syntax of doctools documents. The lexical level of the language was covered in the previous section.</p>
<p>Regarding the syntax of the (E)BNF itself</p>
<dl> 
<dt>[1]</dt> 
<dd>The construct { X } stands for zero or more occurrences of X.</dd> 
<dt>[2]</dt> 
<dd>The construct [ X ] stands for zero or one occurrence of X.</dd> 
<dt>[3]</dt> 
<dd>The construct LIST_BEGIN&lt;X&gt; stands for the markup command <b>list_begin</b> with <b>X</b> as its type argument.</dd>
</dl>
<p>The syntax:</p> <pre>manpage = defs
          MANPAGE_BEGIN
          header
          DESCRIPTION
          body
          MANPAGE_END
          { &lt;WHITE&gt; }
defs    = { INCLUDE | VSET | &lt;WHITE&gt; }
header  = { TITLEDESC | MODDESC | COPYRIGHT | REQUIRE | defs | xref }
xref    = KEYWORDS | SEE_ALSO | CATEGORY
body    = paras { SECTION    sbody  }
sbody   = paras { SUBSECTION ssbody }
ssbody  = paras
paras   = tblock { (PARA | NL) tblock }
tblock  = { &lt;TEXT&gt; | defs | markup | xref | an_example | a_list }
markup  = ARG     | CLASS | CMD     | CONST     | EMPH   | FILE
        | FUN     | LB    | METHOD  | NAMESPACE | OPT    | OPTION
        | PACKAGE | RB    | SECTREF | STRONG    | SYSCMD | TERM
        | TYPE    | URI   | USAGE   | VAR       | WIDGET
example = EXAMPLE
        | EXAMPLE_BEGIN extext EXAMPLE_END
extext  = { &lt;TEXT&gt; | defs | markup }
a_list  = LIST_BEGIN&lt;arguments&gt;   argd_list   LIST_END
        | LIST_BEGIN&lt;commands&gt;    cmdd_list   LIST_END
        | LIST_BEGIN&lt;definitions&gt; def_list    LIST_END
        | LIST_BEGIN&lt;enumerated&gt;  enum_list   LIST_END
        | LIST_BEGIN&lt;itemized&gt;    item_list   LIST_END
        | LIST_BEGIN&lt;options&gt;     optd_list   LIST_END
        | LIST_BEGIN&lt;tkoptions&gt;   tkoptd_list LIST_END
argd_list   = [ &lt;WHITE&gt; ] { ARG_DEF      paras }
cmdd_list   = [ &lt;WHITE&gt; ] { CMD_DEF      paras }
def_list    = [ &lt;WHITE&gt; ] { (DEF|CALL)   paras }
enum_list   = [ &lt;WHITE&gt; ] { ENUM         paras }
item_list   = [ &lt;WHITE&gt; ] { ITEM         paras }
optd_list   = [ &lt;WHITE&gt; ] { OPT_DEF      paras }
tkoptd_list = [ &lt;WHITE&gt; ] { TKOPTION_DEF paras }
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>doctools_intro, doctools_lang_cmdref, doctools_lang_faq, doctools_lang_intro</p> <h2>KEYWORDS</h2>
<p>doctools commands, doctools language, doctools markup, doctools syntax, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
