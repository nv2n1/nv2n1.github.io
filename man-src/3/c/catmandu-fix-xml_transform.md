---
title: "Catmandu::Fix::xml_transform(3)"
name: "catmandu-fix-xml_transform"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-xml_transform/"
description: "Catmandu::Fix::xml_transform – transform XML using XSLT stylesheet"
---

<p>Catmandu::Fix::xml_transform – transform XML using XSLT stylesheet</p> <h2>SYNOPSIS</h2>
<pre><code>  # Transforms the 'xml' from marcxml to dublin core xml
  xml_transform('xml',file =&gt; 'marcxml2dc.xsl');</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix transforms XML with an XSLT stylesheet. Based on Catmandu::XML::Transformer the fix will transform and XML string into an XML string, MicroXML (XML::Struct) into MicroXML, and a DOM into a DOM. If the stylesheet is intented to emit text (&quot;&lt;xsl:output method=&quot;text&quot;/&gt;&quot;, however, this fix <i>always</i> transforms produces a string.</p>
<p>One ore multiple XSLT scripts can be specified with argument &quot;file&quot;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>field</dt> 
<dd>Data field to get XML from</dd> 
<dt>file</dt> 
<dd>One or more file names of optional XSLT scripts</dd> 
<dt>format</dt> 
<dd>Optional output format (&quot;string&quot;, &quot;struct&quot;, &quot;simple&quot;, or &quot;dom&quot;)</dd>
</dl>
