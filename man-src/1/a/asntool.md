---
title: "asntool(1)"
name: "asntool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asntool/"
description: "asntool – process ASN.1 module specifications"
---

<p>asntool – process ASN.1 module specifications</p> <h2>SYNOPSIS</h2>
<pre><code>asntool [-] [-B filename] [-D N] [-F N] [-G] [-I str] [-J type] [-K str] [-L str] [-M filename,...] [-N N] [-P str] [-Q] [-S filename] [-T filename] [-U N] [-V] [-X filename] [-Z] [-b N] [-d filename] [-e filename] [-f filename] [-l filename] -m filename [-o filename] [-p filename] [-t str] [-v filename] [-w N] [-x filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>asntool</b> reads, validates, and displays ASN.1 module specifications.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-B</b> <i>filename</i></dt> 
<dd>Generate objects and code in files named <i>filename</i>.*</dd> 
<dt><b>-D</b> <i>N</i></dt> 
<dd>Debugging level for code generation:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No debugging (default)</dd> 
<dt>1</dt> 
<dd>Shallow debugging</dd> 
<dt>2</dt> 
<dd>Deep debugging</dd> 
<dt>3-9</dt> 
<dd>Same as 2</dd>
</dl> <dl> 
<dt><b>-F</b> <i>N</i></dt> 
<dd>Fix non-printing characters:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Replace with #, post ERROR (default)</dd> 
<dt>1</dt> 
<dd>Replace with # silently</dd> 
<dt>2</dt> 
<dd>Pass through silently</dd> 
<dt>3</dt> 
<dd>Replace with #, post FATAL</dd>
</dl> <dl> 
<dt><b>-G</b></dt> 
<dd>Generate object loader .c and .h files</dd> 
<dt><b>-I</b> <i>str</i></dt> 
<dd>Put &quot;#include <i>str</i>&quot; in generated .c file</dd> 
<dt><b>-J</b> <i>type</i></dt> 
<dd>Register type <i>type</i> with object manager</dd> 
<dt><b>-K</b> <i>str</i></dt> 
<dd>In generated .c, force name of #included asn header to <i>str</i></dd> 
<dt><b>-L</b> <i>str</i></dt> 
<dd>Label registered type as <i>str</i></dd> 
<dt><b>-M</b> <i>filename,...</i></dt> 
<dd>Search the ASN.1 modules in <i>filename,...</i> for external references</dd> 
<dt><b>-N</b> <i>N</i></dt> 
<dd>UTF8 input conversion:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Convert silently (default)</dd> 
<dt>1</dt> 
<dd>Convert, post WARNING first time</dd> 
<dt>2</dt> 
<dd>Convert, post WARNING each time</dd> 
<dt>3</dt> 
<dd>Do not convert</dd>
</dl> <dl> 
<dt><b>-P</b> <i>str</i></dt> 
<dd>XML module prefix for <b>DOCTYPE</b></dd> 
<dt><b>-Q</b></dt> 
<dd>Use quoted syntax form for generated include files</dd> 
<dt><b>-S</b> <i>filename</i></dt> 
<dd>Send debugging output to <i>filename</i> rather than stderr</dd> 
<dt><b>-T</b> <i>filename</i></dt> 
<dd>Dump ASN.1 tree to <i>filename</i></dd> 
<dt><b>-U</b> <i>N</i></dt> 
<dd>UTF8 output conversion:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Convert silently (default)</dd> 
<dt>1</dt> 
<dd>Convert, post WARNING first time</dd> 
<dt>2</dt> 
<dd>Convert, post WARNING each time</dd> 
<dt>3</dt> 
<dd>Do not convert</dd>
</dl> <dl> 
<dt><b>-V</b></dt> 
<dd>Force CHOICE objects to use custom structures rather than ValNodePtrs, for compatibility with some old hand-coded object loaders.</dd> 
<dt><b>-X</b> <i>filename</i></dt> 
<dd>Write XML DTD to <i>filename</i>. If <i>filename</i> is &quot;m&quot;, print each module to a separate file.</dd> 
<dt><b>-Z</b></dt> 
<dd>Bit twiddle for optional zero value base slots</dd> 
<dt><b>-b</b> <i>N</i></dt> 
<dd>Use <i>N</i>-byte buffers (default = 1024; anything between 512 and 10000 is legal)</dd> 
<dt><b>-d</b> <i>filename</i></dt> 
<dd>Read binary values from <i>filename</i> (requires <b>-t</b>)</dd> 
<dt><b>-e</b> <i>filename</i></dt> 
<dd>Write binary values to <i>filename</i></dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Write ASN.1 module to <i>filename</i></dd> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Write ASN.1 loader to <i>filename</i></dd> 
<dt><b>-m</b> <i>filename</i></dt> 
<dd>Read ASN.1 module from <i>filename</i></dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Write header to <i>filename</i></dd> 
<dt><b>-p</b> <i>filename</i></dt> 
<dd>Write print values to <i>filename</i></dd> 
<dt><b>-t</b> <i>str</i></dt> 
<dd>Expect binary values to have type <i>str</i></dd> 
<dt><b>-v</b> <i>filename</i></dt> 
<dd>Read print values from <i>filename</i></dd> 
<dt><b>-w</b> <i>N</i></dt> 
<dd>Limit values in #defines to <i>N</i> bits (default = 31; anything between 31 and 128 is legal)</dd> 
<dt><b>-x</b> <i>filename</i></dt> 
<dd>Write XML data to <i>filename</i></dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
