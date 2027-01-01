---
title: "xmlschema-xml2json(1)"
name: "xmlschema-xml2json"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlschema-xml2json/"
description: "xmlschema-xml2json – XML to JSON converter"
---

<p>xmlschema-xml2json – XML to JSON converter</p> <h2>DESCRIPTION</h2>
<p>usage: xmlschema-xml2json [OPTION]... [FILE]... Try 'xmlschema-xml2json <b>--help</b>' for more information.</p>
<p>decode a set of XML files to JSON.</p> <h3>positional arguments:</h3>
<dl> 
<dt>[XML_FILE ...]</dt> 
<dd>XML files to be decoded to JSON.</dd>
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
<dd>indentation for a pretty-printed JSON output (default is the most compact representation)</dd> 
<dt><b>--lazy</b></dt> 
<dd>use lazy decoding mode (slower but use less memory).</dd> 
<dt><b>--defuse</b> (always, remote, never)</dt> 
<dd>when to defuse XML data, on remote resources for default.</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>where to write the encoded XML files, current dir by default.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>do not prompt before overwriting.</dd>
</dl>
