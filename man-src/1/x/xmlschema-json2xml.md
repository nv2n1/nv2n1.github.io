---
title: "xmlschema-json2xml(1)"
name: "xmlschema-json2xml"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlschema-json2xml/"
description: "xmlschema-json2xml – JSON to XML converter"
---

<p>xmlschema-json2xml – JSON to XML converter</p> <h2>DESCRIPTION</h2>
<p>usage: xmlschema-json2xml [OPTION]... [FILE]... Try 'xmlschema-json2xml <b>--help</b>' for more information.</p>
<p>encode a set of JSON files to XML.</p> <h3>positional arguments:</h3>
<dl> 
<dt>[JSON_FILE ...]</dt> 
<dd>JSON files to be encoded to XML.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b></dt> 
<dd>increase output verbosity.</dd> 
<dt><b>--schema</b> PATH</dt> 
<dd>path or URL to an XSD schema.</dd> 
<dt><b>--version</b> VERSION</dt> 
<dd>XSD schema validator to use (default is 1.0).</dd> 
<dt><b>-L</b> URI/URL URI/URL</dt> 
<dd>schema location hint overrides.</dd> 
<dt><b>--converter</b> NAME</dt> 
<dd>use a different XML to JSON convention instead of the default converter. Option value can be one of ('unordered', 'parker', 'badgerfish', 'gdata', 'abdera', 'jsonml', 'columnar').</dd> 
<dt><b>--indent</b> INDENT</dt> 
<dd>indentation for XML output (default is 4 spaces)</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>where to write the encoded XML files, current dir by default.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>do not prompt before overwriting</dd>
</dl>
