---
title: "bibtex(3)"
name: "bibtex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bibtex/"
description: "bibtex – Parse bibtex files"
---

<p>bibtex – Parse bibtex files</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require bibtex ?0.8?</p><p>::bibtex::parse ?options? ?text?</p><p>::bibtex::parse text</p><p>::bibtex::parse ?-command cmd? -channel chan</p><pre><code>::bibtex::parse ?-recordcommand recordcmd? ?-preamblecommand preamblecmd? ?-stringcommand stringcmd? ?-commentcommand commentcmd? ?-progresscommand progresscmd? ?-casesensitivestrings bool? (text | -channel chan)</code></pre><p>::bibtex::wait token</p><p>::bibtex::destroy token</p><p>::bibtex::addStrings token stringdict</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for the parsing of bibliographies in BibTeX format.</p>
<dl> 
<dt><b>::bibtex::parse</b> ?<i>options</i>? ?<i>text</i>?</dt> 
<dd>This is the general form of the command for parsing a bibliography. Depending on the options used to invoke it it will either return a token for the parser, or the parsed entries of the input bibliography. Instead of performing an immediate parse returning a predefined format the command can also enter an event-based parsing style where all relevant entries in the input are reported through callback commands, in the style of SAX.</dd> 
<dt><b>::bibtex::parse</b> <i>text</i></dt> 
<dd>In this form the command will assume that the specified <i>text</i> is a bibliography in BibTeX format, parse it, and then return a list containing one element per record found in the bibliography. Note that comments, string definitions, preambles, etc. will not show up in the result. Each element will be a list containing record type, bibliography key and record data, in this order. The record data will be a dictionary, its keys the keys of the record, with the associated values.</dd> 
<dt><b>::bibtex::parse</b> ?<b>-command</b> <i>cmd</i>? <b>-channel</b> <i>chan</i></dt> 
<dd>In this form the command will reads the bibliography from the specified Tcl channel <i>chan</i> and then returns the same data structure as described above. <p>If however the option <b>-command</b> is specified the result will be a handle for the parser instead and all processing will be incremental and happen in the background. When the input has been exhausted the callback <i>cmd</i> will be invoked with the result of the parse. The exact definition for the callback is</p>  </dd>
</dl> <dl> 
<dt><b>cmd</b> <i>token</i> <i>parseresult</i></dt> 
<dd>The parse result will have the structure explained above, for the simpler forms of the parser.</dd>
</dl> <p><i>Note</i> that the parser will <i>not</i> close the channel after it has exhausted it. This is still the responsibility of the user of the parser.</p>
<dl> 
<dt><b>::bibtex::parse</b> ?<b>-recordcommand</b> <i>recordcmd</i>? ?<b>-preamblecommand</b> <i>preamblecmd</i>? ?<b>-stringcommand</b> <i>stringcmd</i>? ?<b>-commentcommand</b> <i>commentcmd</i>? ?<b>-progresscommand</b> <i>progresscmd</i>? ?<b>-casesensitivestrings</b> <i>bool</i>? (<i>text</i> | <b>-channel</b> <i>chan</i>)</dt> 
<dd>This is the most low-level form for the parser. The returned result will be a handle for the parser. During processing it will invoke the invoke the specified callback commands for each type of data found in the bibliography. <p>The processing will be incremental and happen in the background if, and only if a Tcl channel <i>chan</i> is specified. For a <i>text</i> the processing will happen immediately and all callbacks will be invoked before the command itself returns.</p> <p>The callbacks, i.e. <i>*cmd</i>, are all command prefixes and will be invoked with additional arguments appended to them. The meaning of the arguments depends on the callback and is explained below. The first argument will however always be the handle of the parser invoking the callback.</p> </dd>
</dl> <dl> 
<dt><b>-casesensitivestrings</b></dt> 
<dd>This option takes a boolean value. When set string macro processing becomes case-sensitive. The default is case-insensitive string macro processing.</dd> 
<dt><b>recordcmd</b> <i>token</i> <i>type</i> <i>key</i> <i>recorddict</i></dt> 
<dd>This callback is invoked whenever the parser detects a bibliography record in the input. Its arguments are the record type, the bibliography key for the record, and a dictionary containing the keys and values describing the record. Any string macros known to the parser have already been expanded.</dd> 
<dt><b>preamblecmd</b> <i>token</i> <i>preambletext</i></dt> 
<dd>This callback is invoked whenever the parser detects an @preamble block in the input. The only additional argument is the text found in the preamble block. By default such entries are ignored.</dd> 
<dt><b>stringcmd</b> <i>token</i> <i>stringdict</i></dt> 
<dd>This callback is invoked whenever the parser detects an @string-based macro definition in the input. The argument is a dictionary with the macro names as keys and their replacement strings as values. By default such definitions are added to the parser state for use in future bibliography records.</dd> 
<dt><b>commentcmd</b> <i>token</i> <i>commenttext</i></dt> 
<dd>This callback is invoked whenever the parser detects a comment in the input. The only additional argument is the comment text. By default such entries are ignored.</dd> 
<dt><b>progresscmd</b> <i>token</i> <i>percent</i></dt> 
<dd>This callback is invoked during processing to tell the user about the progress which has been made. Its argument is the percentage of data processed, as integer number between <b>0</b> and <b>100</b>. In the case of incremental processing the perecentage will always be <b>-1</b> as the total number of entries is not known beforehand.</dd>
</dl> 
<dl> 
<dt><b>::bibtex::wait</b> <i>token</i></dt> 
<dd>This command waits for the parser represented by the <i>token</i> to complete and then returns. The returned result is the empty string.</dd> 
<dt><b>::bibtex::destroy</b> <i>token</i></dt> 
<dd>This command cleans up all internal state associated with the parser represented by the handle <i>token</i>, effectively destroying it. This command can be called from within the parser callbacks to terminate processing.</dd> 
<dt><b>::bibtex::addStrings</b> <i>token</i> <i>stringdict</i></dt> 
<dd>This command adds the macro definitions stored in the dictionary <i>stringdict</i> to the parser represented by the handle <i>token</i>. <p>The dictionary keys are the macro names and the values their replacement strings. This command has the correct signature for use as a <b>-stringcommand</b> callback in an invokation of the command <b>::bibtex::parse</b>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bibtex</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>bibliography, bibtex, parsing, text processing</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 for documentation, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
