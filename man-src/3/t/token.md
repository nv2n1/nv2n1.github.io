---
title: "token(3)"
name: "token"
section: "3"
letter: "t"
url: "/docs/linux/man/3-token/"
description: "string::token – Regex based iterative lexing"
---

<p>string::token – Regex based iterative lexing</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require string::token ?1.1?</p><p>package require fileutil</p><p>::string token text lex string</p><p>::string token file lex path</p><p>::string token chomp lex startvar string resultvar</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for regular expression based lexing (tokenization) of strings.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::string token text</b> <i>lex</i> <i>string</i></dt> 
<dd>This command takes an ordered dictionary <i>lex</i> mapping regular expressions to labels, and tokenizes the <i>string</i> according to this dictionary. <p>The result of the command is a list of tokens, where each token is a 3-element list of label, start- and end-index in the <i>string</i>.</p> <p>The command will throw an error if it is not able to tokenize the whole string.</p> </dd> 
<dt><b>::string token file</b> <i>lex</i> <i>path</i></dt> 
<dd>This command is a convenience wrapper around <b>::string token text</b> above, and <b>fileutil::cat</b>, enabling the easy tokenization of whole files. <i>Note</i> that this command loads the file wholly into memory before starting to process it. <p>If the file is too large for this mode of operation a command directly based on <b>::string token chomp</b> below will be necessary.</p> </dd> 
<dt><b>::string token chomp</b> <i>lex</i> <i>startvar</i> <i>string</i> <i>resultvar</i></dt> 
<dd>This command is the work horse underlying <b>::string token text</b> above. It is exposed to enable users to write their own lexers, which, for example may apply different lexing dictionaries according to some internal state, etc. <p>The command takes an ordered dictionary <i>lex</i> mapping regular expressions to labels, a variable <i>startvar</i> which indicates where to start lexing in the input <i>string</i>, and a result variable <i>resultvar</i> to extend.</p> <p>The result of the command is a tri-state numeric code indicating one of</p> </dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>No token found.</dd> 
<dt><b>1</b></dt> 
<dd>Token found.</dd> 
<dt><b>2</b></dt> 
<dd>End of string reached.</dd>
<dd>Note that recognition of a token from <i>lex</i> is started at the character index in <i>startvar</i>. <p>If a token was recognized (status <b>1</b>) the command will update the index in <i>startvar</i> to point to the first character of the <i>string</i> past the recognized token, and it will further extend the <i>resultvar</i> with a 3-element list containing the label associated with the regular expression of the token, and the start- and end-character-indices of the token in <i>string</i>.</p> <p>Neither <i>startvar</i> nor <i>resultvar</i> will be updated if no token is recognized at all.</p> <p>Note that the regular expressions are applied (tested) in the order they are specified in <i>lex</i>, and the first matching pattern stops the process. Because of this it is recommended to specify the patterns to lex with from the most specific to the most general.</p> <p>Further note that all regex patterns are implicitly prefixed with the constraint escape <b>A</b> to ensure that a match starts exactly at the character index found in <i>startvar</i>.</p> </dd></dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>lexing, regex, string, tokenization</p> <h2>CATEGORY</h2>
<p>Text processing</p>
