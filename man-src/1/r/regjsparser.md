---
title: "regjsparser(1)"
name: "regjsparser"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regjsparser/"
description: "regjsparser – Parser of Javascript regular expressions"
---

<p>regjsparser – Parser of Javascript regular expressions</p> <h2>SYNOPSIS</h2>
<p>regjsparser [regex ...]</p><p>regjsparser [-f | --flags] [flags] [regex ...]</p><p>regjsparser [-v | --version]</p><p>regjsparser [-h | --help]</p><h2>OPTIONS</h2>
<p><b>flags</b> flags to set options</p>
<dl> 
<dt><b>version</b></dt> 
<dd>prints the version</dd> 
<dt><b>help</b></dt> 
<dd>prints help screen  </dd>
</dl> <h2>FLAGS</h2>
<p>Currently, only u to enable Unicode support is available.</p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd>regjsparser '^foo.bar$' <p>regjsparser '[a-zA-Z0-9]'</p> <p>regjsparser -f u '^foo.bar$'</p> </dd>
</dl>
