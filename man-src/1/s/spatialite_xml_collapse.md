---
title: "spatialite_xml_collapse(1)"
name: "spatialite_xml_collapse"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_xml_collapse/"
description: "spatialite_xml_collapse – simplify any DB-file created by spatialite_xml_load(1)"
---

<p>spatialite_xml_collapse – simplify any DB-file created by spatialite_xml_load(1)</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_xml_collapse
[-h] [-d pathname] [-dd] [-nl num] [-jo] [-cs num] [-m]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_xml_collapse</b> is intended to simplify (by collapsing any not strictly required ramification) any DB-file created by <b>spatialite_xml_load</b>(1).</p>
<p>Collapsing a DB-file is a final irreversible operation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-dd</b>, <b>--delete-duplicates</b></dt> 
<dd>remove all duplicate rows except one</dd> 
<dt><b>-nl</b> <i>num</i>, <b>--nl-level</b> <i>num</i></dt> 
<dd>tree-level for table-names (default: 0)</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe [but faster] mode</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd>
</dl>
