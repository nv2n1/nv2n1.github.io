---
title: "token_shell(3)"
name: "token_shell"
section: "3"
letter: "t"
url: "/docs/linux/man/3-token_shell/"
description: "string::token::shell – Parsing of shell command line"
---

<p>string::token::shell – Parsing of shell command line</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require string::token::shell ?1.3?</p><p>package require string::token ?1?</p><p>package require fileutil</p><p>::string token shell ?-indices? ?-partial? ?--? string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command which parses a line of text using basic <b>sh</b>-syntax into a list of words.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::string token shell</b> ?<b>-indices</b>? ?<b>-partial</b>? ?--? <i>string</i></dt> 
<dd>This command parses the input <i>string</i> under the assumption of it following basic <b>sh</b>-syntax. The result of the command is a list of words in the <i>string</i>. An error is thrown if the input does not follow the allowed syntax. The behaviour can be modified by specifying any of the two options <b>-indices</b> and <b>-partial</b>.</dd>
</dl> <dl> 
<dt><b>--</b></dt> 
<dd>When specified option parsing stops at this point. This option is needed if the input <i>string</i> may start with dash. In other words, this is pretty much required if <i>string</i> is user input.</dd> 
<dt><b>-indices</b></dt> 
<dd>When specified the output is not a list of words, but a list of 4-tuples describing the words. Each tuple contains the type of the word, its start- and end-indices in the input, and the actual text of the word. <p>Note that the length of the word as given by the indices can differ from the length of the word found in the last element of the tuple. The indices describe the words extent in the input, including delimiters, intra-word quoting, etc. whereas for the actual text of the word delimiters are stripped, intra-word quoting decoded, etc.</p> <p>The possible token types are</p> </dd>
</dl> <dl> 
<dt><b>PLAIN</b></dt> 
<dd>Plain word, not quoted.</dd> 
<dt><b>D:QUOTED</b></dt> 
<dd>Word is delimited by double-quotes.</dd> 
<dt><b>S:QUOTED</b></dt> 
<dd>Word is delimited by single-quotes.</dd> 
<dt><b>D:QUOTED:PART</b></dt> 
 
<dt><b>S:QUOTED:PART</b></dt> 
<dd>Like the previous types, but the word has no closing quote, i.e. is incomplete. These token types can occur if and only if the option <b>-partial</b> was specified, and only for the last word of the result. If the option <b>-partial</b> was not specified such incomplete words cause the command to thrown an error instead.</dd>
</dl> <dl> 
<dt><b>-partial</b></dt> 
<dd>When specified the parser will accept an incomplete quoted word (i.e. without closing quote) at the end of the line as valid instead of throwing an error.</dd>
</dl> <p>The basic shell syntax accepted here are unquoted, single- and double-quoted words, separated by whitespace. Leading and trailing whitespace are possible too, and stripped. Shell variables in their various forms are <i>not</i> recognized, nor are sub-shells. As for the recognized forms of words, see below for the detailed specification.</p> <dl> 
<dt><b>single-quoted word</b></dt> 
<dd>A single-quoted word begins with a single-quote character, i.e. <b>'</b> (ASCII 39) followed by zero or more unicode characters not a single-quote, and then closed by a single-quote. <p>The word must be followed by either the end of the string, or whitespace. A word cannot directly follow the word.</p> </dd> 
<dt><b>double-quoted word</b></dt> 
<dd>A double-quoted word begins with a double-quote character, i.e. <b>&quot;</b> (ASCII 34) followed by zero or more unicode characters not a double-quote, and then closed by a double-quote. <p>Contrary to single-quoted words a double-quote can be embedded into the word, by prefacing, i.e. escaping, i.e. quoting it with a backslash character <b>\</b> (ASCII 92). Similarly a backslash character must be quoted with itself to be inserted literally.</p> </dd> 
<dt><b>unquoted word</b></dt> 
<dd>Unquoted words are not delimited by quotes and thus cannot contain whitespace or single-quote characters. Double-quote and backslash characters can be put into unquoted words, by quting them like for double-quoted words.</dd> 
<dt><b>whitespace</b></dt> 
<dd>Whitespace is any unicode space character. This is equivalent to <b>string is space</b>, or the regular expression \\s. <p>Whitespace may occur before the first word, or after the last word. Whitespace must occur between adjacent words.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>bash, lexing, parsing, shell, string, tokenization</p> <h2>CATEGORY</h2>
<p>Text processing</p>
