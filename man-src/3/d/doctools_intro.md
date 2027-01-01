---
title: "doctools_intro(3)"
name: "doctools_intro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctools_intro/"
description: "doctools_intro – doctools introduction"
---

<p>doctools_intro – doctools introduction</p> <h2>DESCRIPTION</h2>
<p><i>doctools</i> (short for <i>documentation tools</i>) stands for a set of related, yet different, entities which are working together for the easy creation and transformation of documentation. These are</p>
<dl> 
<dt>[1]</dt> 
<dd>A tcl based language for the semantic markup of text. Markup is represented by Tcl commands interspersed with the actual text.</dd> 
<dt>[2]</dt> 
<dd>A package providing the ability to read and transform texts written in that markup language. It is important to note that the actual transformation of the input text is delegated to plugins.</dd> 
<dt>[3]</dt> 
<dd>An API describing the interface between the package above and a plugin.</dd>
</dl>
<p>Which of the more detailed documents are relevant to the reader of this introduction depends on their role in the documentation process.</p>
<dl> 
<dt>[1]</dt> 
<dd>A <i>writer</i> of documentation has to understand the markup language itself. A beginner to doctools should read the more informally written <i>doctools language introduction</i> first. Having digested this the formal <i>doctools language syntax</i> specification should become understandable. A writer experienced with doctools may only need the <i>doctools language command reference</i> from time to time to refresh her memory. <p>While a document is written the <b>dtplite</b> application can be used to validate it, and after completion it also performs the conversion into the chosen system of visual markup, be it *roff, HTML, plain text, wiki, etc.</p> </dd> 
<dt>[2]</dt> 
<dd>A <i>processor</i> of documentation written in the <i>doctools</i> markup language has to know which tools are available for use. <p>The main tool is the aforementioned <b>dtplite</b> application provided by Tcllib. A more powerful one (in terms of options and ability to configure it) is the <b>dtp</b> application, provided by Tclapps. At the bottom level, common to both applications, however sits the package <b>doctools</b>, providing the basic facilities to read and process files containing text in the doctools format.</p> </dd> 
<dt>[3]</dt> 
<dd>At last, but not least, <i>plugin writers</i> have to understand the interaction between the <b>doctools</b> package and its plugins, as described in the <i>doctools plugin API reference</i>.</dd>
</dl> <h2>RELATED FORMATS</h2>
<p>doctools does not stand alone, it has two companion formats. These are called <i>docidx</i> and <i>doctoc</i>, and they are for the markup of <i>keyword indices</i>, and <i>tables of contents</i>, respectively. They are described in their own sets of documents, starting at the <i>docidx introduction</i> and the <i>doctoc introduction</i>, respectively.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx_intro, doctoc_intro, doctools, doctools_lang_cmdref, doctools_lang_faq, doctools_lang_intro, doctools_lang_syntax, doctools_plugin_apiref</p> <h2>KEYWORDS</h2>
<p>markup, semantic markup</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
