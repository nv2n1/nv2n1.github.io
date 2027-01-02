---
title: "spatialite_xml_load(1)"
name: "spatialite_xml_load"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_xml_load/"
description: "spatialite_xml_load – parse any XML document, and create and populate a DB-file"
---

<p>spatialite_xml_load – parse any XML document, and create and populate a DB-file</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_xml_load
[-h] [-x pathname] [-d pathname] [-cg] [-xl] [-nl num] [-pl num] [-jo] [-cs num] [-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_xml_load</b> will parse any generic XML document of unlimited complexity, and will consequently create and populate a DB-file faithfully translating the XML tree into many relationally joined DBMS tables.</p>
<p>The whole translation is performed in such a way so to be sure that absolutely no information will be never lost or suppressed.</p>
<p>If two (or even more) XML files share exactly the same identical logical layout (i.e. they all support the same identical formal schema definition) this tool is capable to merge all them within the same DB-file.</p>
<p>There are no imposed size-limits: some huge GML files as big as many GBs have been successfully loaded by using this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-x</b> <i>pathname</i>, <b>--xml-path</b> <i>pathname</i></dt> 
<dd>the XML file path</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-cg</b>, <b>--collapsed-gml</b></dt> 
<dd>collapsed GML Geometries</dd> 
<dt><b>-xl</b>, <b>--xlink-href</b></dt> 
<dd>special GML xlink:href handling</dd> 
<dt><b>-nl</b> <i>num</i>, <b>--nl-level</b> <i>num</i></dt> 
<dd>tree-level for table-names (default: 0)</dd> 
<dt><b>-pl</b> <i>num</i>, <b>--parent-levels</b> <i>num</i></dt> 
<dd>how many ancestors for table-names (default: \-1)</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe [but faster] mode</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd>
</dl>
