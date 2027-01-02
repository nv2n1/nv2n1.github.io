---
title: "ktImportXML(1)"
name: "ktimportxml"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportxml/"
description: "ktImportXML – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportXML – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart from xml data describing each node and how the chart should look.</p>
<p>ktImportXML [options] &lt;XML_file&gt;</p>
<dl> 
<dt>XML_file</dt> 
<dd>A file containing XML tags that specify chart attributes and describe the node hierarchy. An XML header is not necessary. For a complete description of XML tags, see: https://sourceforge.net/p/krona/wiki/KronaTools/</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'xml.krona.html']</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd>
</dl>
