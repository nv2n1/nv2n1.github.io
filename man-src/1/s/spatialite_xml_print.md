---
title: "spatialite_xml_print(1)"
name: "spatialite_xml_print"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_xml_print/"
description: "spatialite_xml_print – export a single XML file corresponding to the current DB-file content"
---

<p>spatialite_xml_print – export a single XML file corresponding to the current DB-file content</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_xml_print
[-h] [-d pathname] [-x pathname] [-cs num] [-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_xml_print</b> is intended to export a single XML file corresponding to the current DB-file content.</p>
<p>It's useful i.e. when you've some way modified the original contents by performing some SQL operation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB [INPUT] path</dd> 
<dt><b>-x</b> <i>pathname</i>, <b>--xml-path</b> <i>pathname</i></dt> 
<dd>the XML file [OUTPUT] path</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd>
</dl>
