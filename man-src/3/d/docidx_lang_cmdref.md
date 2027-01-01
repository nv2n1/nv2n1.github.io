---
title: "docidx_lang_cmdref(3)"
name: "docidx_lang_cmdref"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docidx_lang_cmdref/"
description: "docidx_lang_cmdref – docidx language command reference"
---

<p>docidx_lang_cmdref – docidx language command reference</p> <h2>SYNOPSIS</h2>
<p>comment plaintext</p><p>include filename</p><p>index_begin text title</p><p>index_end</p><p>key text</p><p>lb</p><p>manpage file text</p><p>rb</p><p>url url label</p><p>vset varname value</p><p>vset varname</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This document specifies both names and syntax of all the commands which together are the docidx markup language, version 1. As this document is intended to be a reference the commands are listed in alphabetical order, and the descriptions are relatively short. A beginner should read the much more informally written <i>docidx language introduction</i> first.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>comment</b> <i>plaintext</i></dt> 
<dd>Index markup. The argument text is marked up as a comment standing outside of the actual text of the document. Main use is in free-form text.</dd> 
<dt><b>include</b> <i>filename</i></dt> 
<dd>Templating. The contents of the named file are interpreted as text written in the docidx markup and processed in the place of the include command. The markup in the file has to be self-contained. It is not possible for a markup command to cross the file boundaries.</dd> 
<dt><b>index_begin</b> <i>text</i> <i>title</i></dt> 
<dd>Document structure. The command to start an index. The arguments are a label for the whole group of documents the index refers to (<i>text</i>) and the overall title text for the index (<i>title</i>), without markup. <p>The label often is the name of the package (or extension) the documents belong to.</p> </dd> 
<dt><b>index_end</b></dt> 
<dd>Document structure. Command to end an index. Anything in the document coming after this command is in error.</dd> 
<dt><b>key</b> <i>text</i></dt> 
<dd>Index structure. This command adds the keyword <i>text</i> to the index.</dd> 
<dt><b>lb</b></dt> 
<dd>Text. The command is replaced with a left bracket. Use in free-form text. Required to avoid interpretation of a left bracket as the start of a markup command. Its usage is restricted to the arguments of other markup commands.</dd> 
<dt><b>manpage</b> <i>file</i> <i>text</i></dt> 
<dd>Index structure. This command adds an element to the index which refers to a document. The document is specified through the symbolic name <i>file</i>. The <i>text</i> argument is used to label the reference. <p>Symbolic names are used to preserve the convertibility of this format to any output format. The actual name of the file will be inserted by the chosen formatting engine when converting the input. This will be based on a mapping from symbolic to actual names given to the engine.</p> </dd> 
<dt><b>rb</b></dt> 
<dd>Text. The command is replaced with a right bracket. Use in free-form text. Required to avoid interpretation of a right bracket as the end of a markup command. Its usage is restricted to the arguments of other commands.</dd> 
<dt><b>url</b> <i>url</i> <i>label</i></dt> 
<dd>Index structure. This is the second command to add an element to the index. To refer to a document it is not using a symbolic name however, but a (possibly format-specific) url describing the exact location of the document indexed here.</dd> 
<dt><b>vset</b> <i>varname</i> <i>value</i></dt> 
<dd>Templating. In this form the command sets the named document variable to the specified <i>value</i>. It does not generate output. I.e. the command is replaced by the empty string.</dd> 
<dt><b>vset</b> <i>varname</i></dt> 
<dd>Templating. In this form the command is replaced by the value of the named document variable</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx_intro, docidx_lang_faq, docidx_lang_intro, docidx_lang_syntax</p> <h2>KEYWORDS</h2>
<p>docidx commands, docidx language, docidx markup, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
