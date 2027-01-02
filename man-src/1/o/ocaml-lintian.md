---
title: "ocaml-lintian(1)"
name: "ocaml-lintian"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocaml-lintian/"
description: "ocaml-lintian – Dump OCaml object information for lintian test"
---

<p>ocaml-lintian – Dump OCaml object information for lintian test</p> <h2>SYNOPSIS</h2>
<p>ocaml-lintian [option ...] file ...</p><p>Extract information from various OCaml object and dump them. This information should be reused by lintian OCaml test, without dependency to ocaml tools to extract information.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--package</b> pkg</dt> 
<dd>Set package name for development dependency.</dd> 
<dt><b>--runtime</b> pkg</dt> 
<dd>Set package name for runtime dependency.</dd> 
<dt><b>--version</b> ver</dt> 
<dd>Set package version for dependencies.</dd> 
<dt><b>--checksum</b> str</dt> 
<dd>Checksum to use.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-man</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl>
