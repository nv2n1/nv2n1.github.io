---
title: "xmlschema-validate(1)"
name: "xmlschema-validate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmlschema-validate/"
description: "xmlschema-validate – XML validator"
---

<p>xmlschema-validate – XML validator</p> <h2>DESCRIPTION</h2>
<p>usage: xmlschema-validate [OPTION]... [FILE]... Try 'xmlschema-validate <b>--help</b>' for more information.</p>
<p>validate a set of XML files.</p> <h3>positional arguments:</h3>
<dl> 
<dt>[XML_FILE ...]</dt> 
<dd>XML files to be validated.</dd>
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
<dt><b>--lazy</b></dt> 
<dd>use lazy validation mode (slower but use less memory).</dd> 
<dt><b>--defuse</b> (always, remote, never)</dt> 
<dd>when to defuse XML data, on remote resources for default.</dd>
</dl>
