---
title: "show-pdf-tags(1)"
name: "show-pdf-tags"
section: "1"
letter: "s"
url: "/docs/linux/man/1-show-pdf-tags/"
description: "show-pdf-tags – show the internal Structure Tree of a tagged PDF file"
---

<p>show-pdf-tags – show the internal Structure Tree of a tagged PDF file</p>
 <h2>SYNOPSIS</h2>
<pre><code>show-pdf-tags [&lt;options&gt;] &lt;PDF-File&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>show-pdf-tags</b> script shows the internal Structure Tree of a tagged PDF File.</p>
<p>The structure may be shown using an indented tree display using Unicode line characters, or as XML, or (primarily for debugging) as a linearisation of the Lua table structure obtained from the PDF file.</p>
<p>The XML display will use element names matching the names of the structure elements unless the <b>--map</b> option is used, in which case the standard PDF Structure element names will be used, as specified in the role mapping in the file.</p>
<p>It accepts a single PDF File and outputs to the standard output stream.</p>
<p>Valid &lt;options&gt; are:</p>

<dl> 
<dt> <br/> <b>--help|-h</b> Prints this message and exits</dt> 
 
<dt> <br/> <b>--ignore-case</b> Ignore case when sorting directory listing</dt> 
 
<dt> <br/> <b>--tree</b> (default) Show as tree</dt> 
 
<dt> <br/> <b>--xml</b> Show as XML</dt> 
 
<dt> <br/> <b>--table</b> Show Lua table structure</dt> 
 
<dt> <br/> <b>--map</b> Follow role mapping (xml printer)</dt> 
 
<dt> <br/> <b>--xmp</b> Include XMP XML (xml printer)</dt> 
 
<dt> <br/> <b>--w3c-</b> Add - to w3c namespaces to force browser display</dt> 

</dl>
 <h2>SEE ALSO</h2>
<p>Full manual available via 'texdoc show-pdf-tags'.</p>
<p>Repository : https://github.com/latex3/pdf_structure</p>
<p>Bug tracker: https://github.com/latex3/pdf_structure/issues</p>
 <h2>AUTHORS</h2>
<p>Copyright (C) 2024–2026 The LaTeX Project</p>
