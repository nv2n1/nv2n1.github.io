---
title: "ocaml-md5sums(1)"
name: "ocaml-md5sums"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocaml-md5sums/"
description: "ocaml-md5sum – Use and maintain ocaml md5sums registry files"
---

<p>ocaml-md5sum – Use and maintain ocaml md5sums registry files</p> <h2>SYNOPSIS</h2>
<p>ocaml-md5sum (compute|dep) [option ...] file ...</p><p>ocaml-md5sum update [option ...]</p><p>compute dump the content of the the md5sums files to output. dep compute dependencies of the package, using md5sums files that can be found.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--package</b> pkg</dt> 
<dd>Set package name for development dependency.</dd> 
<dt><b>--runtime</b> pkg</dt> 
<dd>Set package name for runtime dependency.</dd> 
<dt><b>--version</b> ver</dt> 
<dd>Set package version for dependencies.</dd> 
<dt><b>--dump-info</b> fn</dt> 
<dd>Dump ocamlobjinfo to file.</dd> 
<dt><b>--load-info</b> fn</dt> 
<dd>Restore ocamlobjinfo from file.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>--my-version</b></dt> 
<dd>Print ocaml-md5sum version and exit.</dd> 
<dt><b>--nodefined</b> unit</dt> 
<dd>Avoid export of OCaml unit into md5sums file.</dd> 
<dt><b>--dump-provides</b> fn</dt> 
<dd>Write provides for the package into given file.</dd> 
<dt><b>--md5sums-dir</b> dir</dt> 
<dd>Add directory to the list of directory looked for md5sums files.</dd> 
<dt><b>--checksum</b> str</dt> 
<dd>Checksum to use.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-man</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl>
