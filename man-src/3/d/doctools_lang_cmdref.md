---
title: "doctools_lang_cmdref(3)"
name: "doctools_lang_cmdref"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctools_lang_cmdref/"
description: "doctools_lang_cmdref – doctools language command reference"
---

<p>doctools_lang_cmdref – doctools language command reference</p> <h2>SYNOPSIS</h2>
<p>arg text</p><p>arg_def type name ?mode?</p><p>bullet</p><p>call args</p><p>category text</p><p>class text</p><p>cmd text</p><p>cmd_def command</p><p>comment plaintext</p><p>const text</p><p>copyright text</p><p>def text</p><p>description</p><p>enum</p><p>emph text</p><p>example text</p><p>example_begin</p><p>example_end</p><p>file text</p><p>fun text</p><p>image name ?label?</p><p>include filename</p><p>item</p><p>keywords args</p><p>lb</p><p>list_begin what</p><p>list_end</p><p>lst_item text</p><p>manpage_begin command section version</p><p>manpage_end</p><p>method text</p><p>moddesc text</p><p>namespace text</p><p>nl</p><p>opt text</p><p>opt_def name ?arg?</p><p>option text</p><p>package text</p><p>para</p><p>rb</p><p>require package ?version...?</p><p>section name</p><p>sectref id ?text?</p><p>sectref-external text</p><p>see_also args</p><p>strong text</p><p>subsection name</p><p>syscmd text</p><p>term text</p><p>titledesc desc</p><p>tkoption_def name dbname dbclass</p><p>type text</p><p>uri text ?text?</p><p>usage args</p><p>var text</p><p>vset varname value</p><p>vset varname</p><p>widget text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This document specifies both names and syntax of all the commands which together are the doctools markup language, version 1. As this document is intended to be a reference the commands are listed in alphabetical order, and the descriptions are relatively short. A beginner should read the much more informally written <i>doctools language introduction</i> first.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>arg</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as the <i>argument</i> of a command. Main uses are the highlighting of command arguments in free-form text, and for the argument parameters of the markup commands <b>call</b> and <b>usage</b>.</dd> 
<dt><b>arg_def</b> <i>type</i> <i>name</i> ?<i>mode</i>?</dt> 
<dd>Text structure. List element. Argument list. Automatically closes the previous list element. Specifies the data-<i>type</i> of the described argument of a command, its <i>name</i> and its i/o-<i>mode</i>. The latter is optional.</dd> 
<dt><b>bullet</b></dt> 
<dd><i>Deprecated</i>. Text structure. List element. Itemized list. See <b>item</b> for the canonical command to open a list item in an itemized list.</dd> 
<dt><b>call</b> <i>args</i></dt> 
<dd>Text structure. List element. Definition list. Automatically closes the previous list element. Defines the term as a command and its arguments. The first argument is the name of the command described by the following free-form text, and all arguments coming after that are descriptions of the command's arguments. It is expected that the arguments are marked up with <b>arg</b>, <b>method</b>, <b>option</b> etc., as is appropriate, and that the command itself is marked up with <b>cmd</b>. It is expected that the formatted term is not only printed in place, but also in the table of contents of the document, or synopsis, depending on the output format.</dd> 
<dt><b>category</b> <i>text</i></dt> 
<dd>Document information. Anywhere. This command registers its plain text arguments as the category this document belongs to. If this command is used multiple times the last value specified is used.</dd> 
<dt><b>class</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>class</i>. The text may have other markup already applied to it. Main use is the highlighting of class names in free-form text.</dd> 
<dt><b>cmd</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as the name of a <i>Tcl command</i>. The text may have other markup already applied to it. Main uses are the highlighting of commands in free-form text, and for the command parameters of the markup commands <b>call</b> and <b>usage</b>.</dd> 
<dt><b>cmd_def</b> <i>command</i></dt> 
<dd>Text structure. List element. Command list. Automatically closes the previous list element. The argument specifies the name of the <i>Tcl command</i> to be described by the list element. Expected to be marked up in the output as if it had been formatted with <b>cmd</b>.</dd> 
<dt><b>comment</b> <i>plaintext</i></dt> 
<dd>Text markup. The argument text is marked up as a comment standing outside of the actual text of the document. Main use is in free-form text.</dd> 
<dt><b>const</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as a <i>constant</i> value. The text may have other markup already applied to it. Main use is the highlighting of constants in free-form text.</dd> 
<dt><b>copyright</b> <i>text</i></dt> 
<dd>Document information. Anywhere. The command registers the plain text argument as a copyright assignment for the manpage. When invoked more than once the assignments are accumulated.</dd> 
<dt><b>def</b> <i>text</i></dt> 
<dd>Text structure. List element. Definition list. Automatically closes the previous list element. The argument text is the term defined by the new list element. Text markup can be applied to it.</dd> 
<dt><b>description</b></dt> 
<dd>Document structure. This command separates the header from the document body. Implicitly starts a section named &quot;DESCRIPTION&quot; (See command <b>section</b>).</dd> 
<dt><b>enum</b></dt> 
<dd>Text structure. List element. Enumerated list. Automatically closes the previous list element.</dd> 
<dt><b>emph</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as emphasized. Main use is for general highlighting of pieces of free-form text without attaching special meaning to the pieces.</dd> 
<dt><b>example</b> <i>text</i></dt> 
<dd>Text structure, Text markup. This command marks its argument up as an <i>example</i>. Main use is the simple embedding of examples in free-form text. It should be used if the example does <i>not</i> need special markup of its own. Otherwise use a sequence of <b>example_begin</b> ... <b>example_end</b>.</dd> 
<dt><b>example_begin</b></dt> 
<dd>Text structure. This commands starts an example. All text until the next <b>example_end</b> belongs to the example. Line breaks, spaces, and tabs have to be preserved literally. Examples cannot be nested.</dd> 
<dt><b>example_end</b></dt> 
<dd>Text structure. This command closes the example started by the last <b>example_begin</b>.</dd> 
<dt><b>file</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as a <i>file</i> or <i>directory</i>, i.e. in general a <i>path</i>. The text may have other markup already applied to it. Main use is the highlighting of paths in free-form text.</dd> 
<dt><b>fun</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>function</i>. The text may have other markup already applied to it. Main use is the highlighting of function names in free-form text.</dd> 
<dt><b>image</b> <i>name</i> ?<i>label</i>?</dt> 
<dd>Text markup. The argument is the symbolic name of an <i>image</i> and replaced with the image itself, if a suitable variant is found by the backend. The second argument, should it be present, will be interpreted the human-readable description of the image, and put into the output in a suitable position, if such is supported by the format. The HTML format, for example, can place it into the <i>alt</i> attribute of image references.</dd> 
<dt><b>include</b> <i>filename</i></dt> 
<dd>Templating. The contents of the named file are interpreted as text written in the doctools markup and processed in the place of the include command. The markup in the file has to be self-contained. It is not possible for a markup command to cross the file boundaries.</dd> 
<dt><b>item</b></dt> 
<dd>Text structure. List element. Itemized list. Automatically closes the previous list element.</dd> 
<dt><b>keywords</b> <i>args</i></dt> 
<dd>Document information. Anywhere. This command registers all its plain text arguments as keywords applying to this document. Each argument is a single keyword. If this command is used multiple times all the arguments accumulate.</dd> 
<dt><b>lb</b></dt> 
<dd>Text. The command is replaced with a left bracket. Use in free-form text. Required to avoid interpretation of a left bracket as the start of a markup command.</dd> 
<dt><b>list_begin</b> <i>what</i></dt> 
<dd>Text structure. This command starts a list. The exact nature of the list is determined by the argument <i>what</i> of the command. This further determines which commands are have to be used to start the list elements. Lists can be nested, i.e. it is allowed to start a new list within a list element. <p>The allowed types (and their associated item commands) are:</p> </dd>
</dl> <dl> 
<dt><b>arguments</b></dt> 
<dd><b>arg_def</b>.</dd> 
<dt><b>commands</b></dt> 
<dd><b>cmd_def</b>.</dd> 
<dt><b>definitions</b></dt> 
<dd><b>def</b> and <b>call</b>.</dd> 
<dt><b>enumerated</b></dt> 
<dd><b>enum</b></dd> 
<dt><b>itemized</b></dt> 
<dd><b>item</b></dd> 
<dt><b>options</b></dt> 
<dd><b>opt_def</b></dd> 
<dt><b>tkoptions</b></dt> 
<dd><b>tkoption_def</b></dd>
</dl> <p>Additionally the following names are recognized as shortcuts for some of the regular types:</p> <dl> 
<dt><b>args</b></dt> 
<dd>Short for <b>arguments</b>.</dd> 
<dt><b>cmds</b></dt> 
<dd>Short for <b>commands</b>.</dd> 
<dt><b>enum</b></dt> 
<dd>Short for <b>enumerated</b>.</dd> 
<dt><b>item</b></dt> 
<dd>Short for <b>itemized</b>.</dd> 
<dt><b>opts</b></dt> 
<dd>Short for <b>options</b>.</dd>
</dl> <p>At last the following names are still recognized for backward compatibility, but are otherwise considered to be <i>deprecated</i>.</p> <dl> 
<dt><b>arg</b></dt> 
<dd><i>Deprecated</i>. See <b>arguments</b>.</dd> 
<dt><b>bullet</b></dt> 
<dd><i>Deprecated</i>. See <b>itemized</b>.</dd> 
<dt><b>cmd</b></dt> 
<dd><i>Deprecated</i>. See <b>commands</b>.</dd> 
<dt><b>opt</b></dt> 
<dd><i>Deprecated</i>. See <b>options</b>.</dd> 
<dt><b>tkoption</b></dt> 
<dd><i>Deprecated</i>. See <b>tkoptions</b>.</dd>
</dl> 
<dl> 
<dt><b>list_end</b></dt> 
<dd>Text structure. This command closes the list opened by the last <b>list_begin</b> command coming before it.</dd> 
<dt><b>lst_item</b> <i>text</i></dt> 
<dd><i>Deprecated</i>. Text structure. List element. Definition list. See <b>def</b> for the canonical command to open a general list item in a definition list.</dd> 
<dt><b>manpage_begin</b> <i>command</i> <i>section</i> <i>version</i></dt> 
<dd>Document structure. The command to start a manpage. The arguments are the name of the <i>command</i> described by the manpage, the <i>section</i> of the manpages this manpage resides in, and the <i>version</i> of the module containing the command. All arguments have to be plain text, without markup.</dd> 
<dt><b>manpage_end</b></dt> 
<dd>Document structure. Command to end a manpage/document. Anything in the document coming after this command is in error.</dd> 
<dt><b>method</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as the name of an <i>object</i> <i>method</i>, i.e. subcommand of a Tcl command. The text may have other markup already applied to it. Main uses are the highlighting of method names in free-form text, and for the command parameters of the markup commands <b>call</b> and <b>usage</b>.</dd> 
<dt><b>moddesc</b> <i>text</i></dt> 
<dd>Document information. Header. Registers the plain text argument as a short description of the module the manpage resides in.</dd> 
<dt><b>namespace</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as a namespace name. The text may have other markup already applied to it. Main use is the highlighting of namespace names in free-form text.</dd> 
<dt><b>nl</b></dt> 
<dd><i>Deprecated</i>. Text structure. See <b>para</b> for the canonical command to insert paragraph breaks into the text.</dd> 
<dt><b>opt</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as <i>optional</i>. The text may have other markup already applied to it. Main use is the highlighting of optional arguments, see the command arg <b>arg</b>.</dd> 
<dt><b>opt_def</b> <i>name</i> ?<i>arg</i>?</dt> 
<dd>Text structure. List element. Option list. Automatically closes the previous list element. Specifies <i>name</i> and arguments of the <i>option</i> described by the list element. It is expected that the name is marked up using <b>option</b>.</dd> 
<dt><b>option</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as <i>option</i>. The text may have other markup already applied to it. Main use is the highlighting of options, also known as command-switches, in either free-form text, or the arguments of the <b>call</b> and <b>usage</b> commands.</dd> 
<dt><b>package</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>package</i>. The text may have other markup already applied to it. Main use is the highlighting of package names in free-form text.</dd> 
<dt><b>para</b></dt> 
<dd>Text structure. This command breaks free-form text into paragraphs. Each command closes the paragraph coming before it and starts a new paragraph for the text coming after it. Higher-level forms of structure are sections and subsections.</dd> 
<dt><b>rb</b></dt> 
<dd>Text. The command is replaced with a right bracket. Use in free-form text. Required to avoid interpretation of a right bracket as the end of a markup command.</dd> 
<dt><b>require</b> <i>package</i> ?<i>version</i>...?</dt> 
<dd>Document information. Header. This command registers its argument <i>package</i> as the name of a package or application required by the described package or application. A set of required versions can be provided as well. This argument can be marked up. The usual markup is <b>opt</b>.</dd> 
<dt><b>section</b> <i>name</i></dt> 
<dd>Text structure. This command starts a new named document section. The argument has to be plain text. Implicitly closes the last paragraph coming before it and also implicitly opens the first paragraph of the new section.</dd> 
<dt><b>sectref</b> <i>id</i> ?<i>text</i>?</dt> 
<dd>Text markup. Formats a reference to the section identified by <i>id</i>. If no <i>text</i> is specified the title of the referenced section is used in the output, otherwise <i>text</i> is used.</dd> 
<dt><b>sectref-external</b> <i>text</i></dt> 
<dd>Text markup. Like <b>sectref</b>, except that the section is assumed to be in a different document and therefore doesn't need to be identified, nor are any checks for existence made. Only the text to format is needed.</dd> 
<dt><b>see_also</b> <i>args</i></dt> 
<dd>Document information. Anywhere. The command defines direct cross-references to other documents. Each argument is a plain text label identifying the referenced document. If this command is used multiple times all the arguments accumulate.</dd> 
<dt><b>strong</b> <i>text</i></dt> 
<dd><i>Deprecated</i>. Text markup. See <b>emph</b> for the canonical command to emphasize text.</dd> 
<dt><b>subsection</b> <i>name</i></dt> 
<dd>Text structure. This command starts a new named subsection of a section. The argument has to be plain text. Implicitly closes the last paragraph coming before it and also implicitly opens the first paragraph of the new subsection.</dd> 
<dt><b>syscmd</b> <i>text</i></dt> 
<dd>Text markup. The argument text is marked up as the name of an external command. The text may have other markup already applied to it. Main use is the highlighting of external commands in free-form text.</dd> 
<dt><b>term</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as unspecific terminology. The text may have other markup already applied to it. Main use is the highlighting of important terms and concepts in free-form text.</dd> 
<dt><b>titledesc</b> <i>desc</i></dt> 
<dd>Document information. Header. Optional. Registers the plain text argument as the title of the manpage. Defaults to the value registered by <b>moddesc</b>.</dd> 
<dt><b>tkoption_def</b> <i>name</i> <i>dbname</i> <i>dbclass</i></dt> 
<dd>Text structure. List element. Widget option list. Automatically closes the previous list element. Specifies the <i>name</i> of the option as used in scripts, the name used by the option database (<i>dbname</i>), and its class (<i>dbclass</i>), i.e. its type. It is expected that the name is marked up using <b>option</b>.</dd> 
<dt><b>type</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>data type</i>. The text may have other markup already applied to it. Main use is the highlighting of data types in free-form text.</dd> 
<dt><b>uri</b> <i>text</i> ?<i>text</i>?</dt> 
<dd>Text markup. The argument is marked up as an <i>uri</i> (i.e. a <i>uniform resource identifier</i>. The text may have other markup already applied to it. Main use is the highlighting of uris in free-form text. The second argument, should it be present, will be interpreted the human-readable description of the uri. In other words, as its label. Without an explicit label the uri will be its own label.</dd> 
<dt><b>usage</b> <i>args</i></dt> 
<dd>Text markup. See <b>call</b> for the full description, this command is syntactically identical, as it is in its expectations for the markup of its arguments. In contrast to <b>call</b> it is however not allowed to generate output where this command occurs in the text. The command is <i>silent</i>. The formatted text may only appear in a different section of the output, for example a table of contents, or synopsis, depending on the output format.</dd> 
<dt><b>var</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>variable</i>. The text may have other markup already applied to it. Main use is the highlighting of variables in free-form text.</dd> 
<dt><b>vset</b> <i>varname</i> <i>value</i></dt> 
<dd>Templating. In this form the command sets the named document variable to the specified <i>value</i>. It does not generate output. I.e. the command is replaced by the empty string.</dd> 
<dt><b>vset</b> <i>varname</i></dt> 
<dd>Templating. In this form the command is replaced by the value of the named document variable</dd> 
<dt><b>widget</b> <i>text</i></dt> 
<dd>Text markup. The argument is marked up as the name of a <i>widget</i>. The text may have other markup already applied to it. Main use is the highlighting of widget names in free-form text.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>doctools_intro, doctools_lang_faq, doctools_lang_intro, doctools_lang_syntax</p> <h2>KEYWORDS</h2>
<p>doctools commands, doctools language, doctools markup, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2010 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
