---
title: "cbordump(1)"
name: "cbordump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbordump/"
description: "cbordump – tinycbor Concise Binary Object Representation (CBOR) library"
---

<p>cbordump – tinycbor Concise Binary Object Representation (CBOR) library</p> <h2>SYNOPSIS</h2>
<pre><code>cbordump [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Interprets FILEs as CBOR binary data and dumps the content to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print a CBOR dump (see RFC 7049) (default)</dd> 
<dt><b>-j</b></dt> 
<dd>Print a JSON equivalent version</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help output and exit</dd>
</dl> <h3>When JSON output is active, the following options are recognized:</h3>
<dl> 
<dt><b>-M</b></dt> 
<dd>Add metadata so converting back to CBOR is possible</dd> 
<dt><b>-O</b></dt> 
<dd>Convert CBOR tags to JSON objects</dd> 
<dt><b>-S</b></dt> 
<dd>Stringify non-text string map keys</dd> 
<dt><b>-U</b></dt> 
<dd>Convert all CBOR byte strings to Base64url regardless of tags</dd>
</dl> <h3>When CBOR dump is active, the following options are recognized:</h3>
<dl> 
<dt><b>-f</b></dt> 
<dd>Show text and byte string fragments</dd> 
<dt><b>-n</b></dt> 
<dd>Show overlong encoding of CBOR numbers and length</dd>
</dl>
