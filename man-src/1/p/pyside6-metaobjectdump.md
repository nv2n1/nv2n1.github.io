---
title: "pyside6-metaobjectdump(1)"
name: "pyside6-metaobjectdump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-metaobjectdump/"
description: "pyside6-metaobjectdump – metaobjectdump"
---

<p>pyside6-metaobjectdump – metaobjectdump</p> <h2>DESCRIPTION</h2>
<p>usage: metaobjectdump.py [-h] [--compact] [--suppress-file] [--quiet]</p>
<dl> 
<dt>[--out-file OUT_FILE]</dt> 
<dd>files [files ...]</dd>
</dl>
<p>Parses Python source code to create QObject metatype information in JSON format for qmltyperegistrar.</p> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>Python source file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--compact</b>, <b>-c</b></dt> 
<dd>Use compact format</dd> 
<dt><b>--suppress-file</b>, <b>-s</b></dt> 
<dd>Suppress inputFile entry (for testing)</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Suppress warnings</dd> 
<dt><b>--out-file</b>, <b>-o</b> OUT_FILE</dt> 
<dd>Write output to file rather than stdout</dd>
</dl>
