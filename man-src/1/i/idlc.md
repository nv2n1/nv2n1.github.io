---
title: "idlc(1)"
name: "idlc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idlc/"
description: "idlc – IDL compiler"
---

<p>idlc – IDL compiler</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>idlc</code></td> <td>[<i>options</i>] <i>FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>idlc</b> generates a language-specific source code representation from IDL files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b> <b><i>MACRO</i><b>=</b><i>VALUE</i>]</b></dt> 
<dd>Define preprocessor macro <i>MACRO</i> to <i>VALUE</i> (default: 1).</dd> 
<dt><b>-E</b></dt> 
<dd>Preprocess only.</dd> 
<dt><b>-f case-sensitive</b></dt> 
<dd>Switch to case-sensitive mode of operation, i.e. allow entities to contain fields that differ only in case.</dd> 
<dt><b>-f keylist</b></dt> 
<dd>Force use of <b>#pragma keylist</b> directive even if annotaions occur in the translation unit.</dd> 
<dt><b>-h</b></dt> 
<dd>Display available options.</dd> 
<dt><b>-I</b> <b><i>PATH</i></b></dt> 
<dd>Add <i>PATH</i> to #include search path</dd> 
<dt><b>-l</b> <b><i>LANGUAGE</i></b></dt> 
<dd>Compile representation for <i>LANGUAGE</i> (default: c).</dd> 
<dt><b>-S</b></dt> 
<dd>Compile only.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written for Debian by Timo Röhling and may be used without restriction.</p>
