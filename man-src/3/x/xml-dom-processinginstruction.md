---
title: "XML::DOM::ProcessingInstruction(3)"
name: "xml-dom-processinginstruction"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-processinginstruction/"
description: "XML::DOM::ProcessingInstruction – An XML processing instruction in XML::DOM"
---

<p>XML::DOM::ProcessingInstruction – An XML processing instruction in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::ProcessingInstruction extends XML::DOM::Node.</p>
<p>It represents a &quot;processing instruction&quot;, used in XML as a way to keep processor-specific information in the text of the document. An example:</p>

<pre> &lt;?PI processing instruction?&gt;
</pre>
<p>Here, &quot;PI&quot; is the target and &quot;processing instruction&quot; is the data.</p> <h3>METHODS</h3>
<dl> 
<dt>getTarget</dt> 
<dd>The target of this processing instruction. XML defines this as being the first token following the markup that begins the processing instruction.</dd> 
<dt>getData and setData (data)</dt> 
<dd>The content of this processing instruction. This is from the first non white space character after the target to the character immediately preceding the ?&gt;.</dd>
</dl>
