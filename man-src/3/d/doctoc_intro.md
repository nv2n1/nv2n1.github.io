---
title: "doctoc_intro(3)"
name: "doctoc_intro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-doctoc_intro/"
description: "doctoc_intro – doctoc introduction"
---

<p>doctoc_intro – doctoc introduction</p> <h2>DESCRIPTION</h2>
<p><i>doctoc</i> (short for <i>documentation tables of contents</i>) stands for a set of related, yet different, entities which are working together for the easy creation and transformation of tables of contents for documentation. These are</p>
<dl> 
<dt>[1]</dt> 
<dd>A tcl based language for the semantic markup of a table of contents. Markup is represented by Tcl commands.</dd> 
<dt>[2]</dt> 
<dd>A package providing the ability to read and transform texts written in that markup language. It is important to note that the actual transformation of the input text is delegated to plugins.</dd> 
<dt>[3]</dt> 
<dd>An API describing the interface between the package above and a plugin.</dd>
</dl>
<p>Which of the more detailed documents are relevant to the reader of this introduction depends on their role in the documentation process.</p>
<dl> 
<dt>[1]</dt> 
<dd>A <i>writer</i> of documentation has to understand the markup language itself. A beginner to doctoc should read the more informally written <i>doctoc language introduction</i> first. Having digested this the formal <i>doctoc language syntax</i> specification should become understandable. A writer experienced with doctoc may only need the <i>doctoc language command reference</i> from time to time to refresh her memory. <p>While a document is written the <b>dtp</b> application can be used to validate it, and after completion it also performs the conversion into the chosen system of visual markup, be it *roff, HTML, plain text, wiki, etc. The simpler <b>dtplite</b> application makes internal use of doctoc when handling directories of documentation, automatically generating a proper table of contents for them.</p> </dd> 
<dt>[2]</dt> 
<dd>A <i>processor</i> of documentation written in the <i>doctoc</i> markup language has to know which tools are available for use. <p>The main tool is the aforementioned <b>dtp</b> application provided by Tcllib. The simpler <b>dtplite</b> does not expose doctoc to the user. At the bottom level, common to both applications, however sits the package <b>doctoools::toc</b>, providing the basic facilities to read and process files containing text in the doctoc format.</p> </dd> 
<dt>[3]</dt> 
<dd>At last, but not least, <i>plugin writers</i> have to understand the interaction between the <b>doctools::toc</b> package and its plugins, as described in the <i>doctoc plugin API reference</i>.</dd>
</dl> <h2>RELATED FORMATS</h2>
<p>doctoc does not stand alone, it has two companion formats. These are called <i>docidx</i> and <i>doctools</i>, and they are for the markup of <i>keyword indices</i>, and general documentation, respectively. They are described in their own sets of documents, starting at the <i>docidx introduction</i> and the <i>doctools introduction</i>, respectively.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx_intro, doctoc_lang_cmdref, doctoc_lang_faq, doctoc_lang_intro, doctoc_lang_syntax, doctoc_plugin_apiref, doctools::toc, doctools_intro</p> <h2>KEYWORDS</h2>
<p>markup, semantic markup, table of contents, toc</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
