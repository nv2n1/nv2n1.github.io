---
title: "saxon-xslt(1)"
name: "saxon-xslt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saxon-xslt/"
description: "saxon-xslt – Apply a given style sheet to a given source XML document"
---

<p>saxon-xslt – Apply a given style sheet to a given source XML document</p> <h2>SYNOPSIS</h2>
<pre><code>java com.icl.saxon.StyleSheet [options] source-doc style-doc {param=value}...</code></pre><h2>DESCRIPTION</h2>
<p>SAXON 6.5.5 from Michael Kay</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Use xml-stylesheet PI, not style-doc argument</dd> 
<dt><b>-ds</b></dt> 
<dd>Use standard tree data structure</dd> 
<dt><b>-dt</b></dt> 
<dd>Use tinytree data structure (default)</dd> 
<dt><b>-o</b> filename</dt> 
<dd>Send output to named file or directory</dd> 
<dt><b>-m</b> classname</dt> 
<dd>Use specified Emitter class for xsl:message output</dd> 
<dt><b>-r</b> classname</dt> 
<dd>Use specified URIResolver class</dd> 
<dt><b>-t</b></dt> 
<dd>Display version and timing information</dd> 
<dt><b>-T</b></dt> 
<dd>Set standard TraceListener</dd> 
<dt><b>-TL</b> classname</dt> 
<dd>Set a specific TraceListener</dd> 
<dt><b>-u</b></dt> 
<dd>Names are URLs not filenames</dd> 
<dt><b>-w0</b></dt> 
<dd>Recover silently from recoverable errors</dd> 
<dt><b>-w1</b></dt> 
<dd>Report recoverable errors and continue (default)</dd> 
<dt><b>-w2</b></dt> 
<dd>Treat recoverable errors as fatal</dd> 
<dt><b>-x</b> classname</dt> 
<dd>Use specified SAX parser for source file</dd> 
<dt><b>-y</b> classname</dt> 
<dd>Use specified SAX parser for stylesheet</dd> 
<dt>-?</dt> 
<dd>Display this message</dd>
</dl> <h2>AUTHOR</h2>
<p>SAXON 6.5.5 from Michael Kay</p>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
