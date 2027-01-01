---
title: "docidx_lang_intro(3)"
name: "docidx_lang_intro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docidx_lang_intro/"
description: "docidx_lang_intro – docidx language introduction"
---

<p>docidx_lang_intro – docidx language introduction</p> <h2>DESCRIPTION</h2>
<p>This document is an informal introduction to version 1 of the docidx markup language based on a multitude of examples. After reading this a writer should be ready to understand the two parts of the formal specification, i.e. the <i>docidx language syntax</i> specification and the <i>docidx language command reference</i>.</p> <h3>FUNDAMENTALS</h3>
<p>While the <i>docidx markup language</i> is quite similar to the <i>doctools markup language</i>, in the broadest terms possible, there is one key difference. An index consists essentially only of markup commands, with no plain text interspersed between them, except for whitespace.</p>
<p>Each markup command is a Tcl command surrounded by a matching pair of <b>[</b> and <b>]</b>. Inside of these delimiters the usual rules for a Tcl command apply with regard to word quotation, nested commands, continuation lines, etc. I.e.</p>
 <pre>    ... [key {markup language}] ...
</pre> <pre>  ... [manpage thefile \
          {file description}] ...
</pre> <h3>BASIC STRUCTURE</h3>
<p>The most simple document which can be written in docidx is</p> <pre>    [index_begin GROUPTITLE TITLE]
    [index_end]
</pre> <p>Not very useful, but valid. This also shows us that all docidx documents consist of only one part where we will list all keys and their references.</p>
<p>A more useful index will contain at least keywords, or short 'keys', i.e. the phrases which were indexed. So:</p> <pre>[index_begin GROUPTITLE TITLE]
[<b>key markup</b>]
[<b>key {semantic markup}]</b>]
[<b>key {docidx markup}</b>]
[<b>key {docidx language}</b>]
[<b>key {docidx commands}</b>]
[index_end]
</pre> <p>In the above example the command <b>key</b> is used to declare the keyword phrases we wish to be part of the index.</p>
<p>However a truly useful index does not only list the keyword phrases, but will also contain references to documents associated with the keywords. Here is a made-up index for all the manpages in the module <i>base64</i>:</p> <pre>[index_begin tcllib/base64 {De- &amp; Encoding}]
[key base64]
[<b>manpage base64</b>]
[key encoding]
[<b>manpage base64</b>]
[<b>manpage uuencode</b>]
[<b>manpage yencode</b>]
[key uuencode]
[<b>manpage uuencode</b>]
[key yEnc]
[<b>manpage yencode</b>]
[key ydecode]
[<b>manpage yencode</b>]
[key yencode]
[<b>manpage yencode</b>]
[index_end]
</pre> <p>In the above example the command <b>manpage</b> is used to insert references to documents, using symbolic file names, with each command belonging to the last <b>key</b> command coming before it.</p>
<p>The other command to insert references is <b>url</b>. In contrast to <b>manpage</b> it uses explicit (possibly format-specific) urls to describe the location of the referenced document. As such this command is intended for the creation of references to external documents which could not be handled in any other way.</p> <h3>ADVANCED STRUCTURE</h3>
<p>In all previous examples we fudged a bit regarding the markup actually allowed to be used before the <b>index_begin</b> command opening the document.</p>
<p>Instead of only whitespace the two templating commands <b>include</b> and <b>vset</b> are also allowed, to enable the writer to either set and/or import configuration settings relevant to the table of contents. I.e. it is possible to write</p> <pre>[<b>include FILE</b>]
[<b>vset VAR VALUE</b>]
[index_begin GROUPTITLE TITLE]
...
[index_end]
</pre><p>Even more important, these two commands are allowed anywhere where a markup command is allowed, without regard for any other structure.</p><pre>[index_begin GROUPTITLE TITLE]
[<b>include FILE</b>]
[<b>vset VAR VALUE</b>]
...
[index_end]
</pre><p>The only restriction <b>include</b> has to obey is that the contents of the included file must be valid at the place of the inclusion. I.e. a file included before <b>index_begin</b> may contain only the templating commands <b>vset</b> and <b>include</b>, a file included after a key may contain only manape or url references, and other keys, etc.</p><h3>ESCAPES</h3>
<p>Beyond the 6 commands shown so far we have two more available. However their function is not the marking up of index structure, but the insertion of characters, namely <b>[</b> and <b>]</b>. These commands, <b>lb</b> and <b>rb</b> respectively, are required because our use of [ and ] to bracket markup commands makes it impossible to directly use [ and ] within the text.</p>
<p>Our example of their use are the sources of the last sentence in the previous paragraph, with some highlighting added.</p> <pre>  ...
  These commands, [cmd lb] and [cmd lb] respectively, are required
  because our use of [<b>lb</b>] and [<b>rb</b>] to bracket markup commands makes it
  impossible to directly use [<b>lb</b>] and [<b>rb</b>] within the text.
  ...
</pre> <h2>FURTHER READING</h2>
<p>Now that this document has been digested the reader, assumed to be a <i>writer</i> of documentation should be fortified enough to be able to understand the formal <i>docidx language syntax</i> specification as well. From here on out the <i>docidx language command reference</i> will also serve as the detailed specification and cheat sheet for all available commands and their syntax.</p>
<p>To be able to validate a document while writing it, it is also recommended to familiarize oneself with Tclapps' ultra-configurable <b>dtp</b>.</p>
<p>On the other hand, docidx is perfectly suited for the automatic generation from doctools documents, and this is the route Tcllib's easy and simple <b>dtplite</b> goes, creating an index for a set of documents behind the scenes, without the writer having to do so on their own.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx_intro, docidx_lang_cmdref, docidx_lang_syntax</p> <h2>KEYWORDS</h2>
<p>docidx commands, docidx language, docidx markup, docidx syntax, markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007-2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
