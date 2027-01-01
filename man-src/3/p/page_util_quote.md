---
title: "page_util_quote(3)"
name: "page_util_quote"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_util_quote/"
description: "page_util_quote – page character quoting utilities"
---

<p>page_util_quote – page character quoting utilities</p> <h2>SYNOPSIS</h2>
<p>package require page::util::quote ?0.2?</p><p>package require snit</p><p>::page::util::quote::unquote char</p><p>::page::util::quote::quote'tcl char</p><p>::page::util::quote::quote'tclstr char</p><p>::page::util::quote::quote'tclcom char</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a few utility commands to convert characters into various forms.</p> <h2>API</h2>
<dl> 
<dt><b>::page::util::quote::unquote</b> <i>char</i></dt> 
<dd>A character, as stored in an abstract syntax tree by a PEG processor (See the packages <b>grammar::peg::interpreter</b>, <b>grammar::me</b>, and their relations), i.e. in some quoted form, is converted into the equivalent Tcl character. The character is returned as the result of the command.</dd> 
<dt><b>::page::util::quote::quote'tcl</b> <i>char</i></dt> 
<dd>This command takes a Tcl character (internal representation) and converts it into a string which is accepted by the Tcl parser, will regenerate the character in question and is 7bit ASCII. The string is returned as the result of this command.</dd> 
<dt><b>::page::util::quote::quote'tclstr</b> <i>char</i></dt> 
<dd>This command takes a Tcl character (internal representation) and converts it into a string which is accepted by the Tcl parser and will generate a human readable representation of the character in question. The string is returned as the result of this command. <p>The string does not use any unprintable characters. It may use backslash-quoting. High UTF characters are quoted to avoid problems with the still prevalent ascii terminals. It is assumed that the string will be used in a double-quoted environment.</p> </dd> 
<dt><b>::page::util::quote::quote'tclcom</b> <i>char</i></dt> 
<dd>This command takes a Tcl character (internal representation) and converts it into a string which is accepted by the Tcl parser when used within a Tcl comment. The string is returned as the result of this command.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>page, parser generator, quoting, text processing</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
