---
title: "dh_ocamlinit(1)"
name: "dh_ocamlinit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_ocamlinit/"
description: "dh_ocamlinit – Substitutes ocaml variables in debian/*.in files with their corresponding value."
---

<p>dh_ocamlinit – Substitutes ocaml variables in debian/*.in files with their corresponding value.</p> <h2>SYNOPSIS</h2>
<pre><code>dh_ocamlinit [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_ocamlinit looks for debian/*.in files and replaces all present variables (like @OCAML_ABI@, @OCamlStdlibDir@ and @OCamlDllDir@) with the corresponding value.</p>
<p>Lines in files debian/*.in prefixed with OPT are only kept when ocaml compilation to native code is supported, lines prefixed with BYTE are only kept when compilation to native code is not supported, and lines prefixed with DYN are kept when dynamic linking is supported. dh_ocamlinit handles additional substitutions by specifying them in the OCAMLINIT_SED environment variable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Clean files generated from present debian/*.in ones and exit. This option is deprecated, use dh_ocamlclean instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh_ocaml</b>(1), <b>dh_ocamlclean</b>(1)</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHOR</h2>
<p>Mehdi Dogguy &lt;mehdi@debian.org&gt;</p>
