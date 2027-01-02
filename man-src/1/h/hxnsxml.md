---
title: "hxnsxml(1)"
name: "hxnsxml"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxnsxml/"
description: "hxnsxml – convert output of hxxmlns back to XML"
---

<p>hxnsxml – convert output of hxxmlns back to XML</p> <h2>SYNOPSIS</h2>
<pre><code>hxnsxml [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxnsxml</b> looks for element and attribute names that start with an XML Namespace in curly braces and converts them into normal element and attribute names paired with an xmlns attribute. E.g., &lt;{http://example.org/foo}bar&gt; is converted to &lt;bar xmlns=&quot;http://example.org/foo&quot;&gt;</p> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the XML file. <b>hxnsxml</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hxxmlns</b>(1),</p>
