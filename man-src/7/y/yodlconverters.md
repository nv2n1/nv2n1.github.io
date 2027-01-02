---
title: "yodlconverters(7)"
name: "yodlconverters"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yodlconverters/"
description: "yodl2... – miscellaneous Yodl converters"
---

<p>yodl2... – miscellaneous Yodl converters</p> <h2>SYNOPSIS</h2>
<pre><code>yodl2... [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the various shell scripts that convert documents in the Yodl language to other formats. The basic converters are:</p>
<dl> 
<dt>o</dt> 
<dd><b>yodl2html</b>(1): converts to HTML, writes a file with the extension <b>.html</b>.</dd> 
<dt>o</dt> 
<dd><b>yodl2man</b>(1): converts to nroff `man’ format, writes <b>.man</b>. Can be further processed with e.g. <b>nroff -Tascii -man</b> <i>file</i><b>.man</b>.</dd> 
<dt>o</dt> 
<dd><b>yodl2latex</b>(1): converts to LaTeX output, writes <b>.latex</b>. Can be further processed with, e.g., <b>latex</b> <i>file</i><b>.latex</b>.</dd> 
<dt>o</dt> 
<dd><b>yodl2txt</b>(1): converts to plain ASCII, writes <b>.txt</b>. This is a very rudimentary converter, a last-resort.  </dd>
</dl> <h2>OPTIONS</h2>
<p>The options are identical to those of the <b>yodl</b>(1) program.</p>
<p>Additionally, the following options are available:</p>
<dl> 
<dt>o</dt> 
<dd>`--no-warnings’: <br/> By default the converters call <b>yodl</b>(1) using the `-w’ flag. The option `--no-warnings’ suppresses this flag.</dd> 
<dt>o</dt> 
<dd>`--intermediate=&lt;filename&gt;’: <br/> By default, files used for the communication between yodl and yodlpost are removed following the conversion. The `--intermediate=&lt;filename&gt;’ option may be provided to retain these files, called `&lt;filename&gt;’ and `&lt;filename&gt;.idx’.  </dd>
</dl> <h2>FILES</h2>
<p>Each <b>yodl2</b><i>format</i> converter requires a file <i>format.yo</i> in Yodl’s include path (e.g., `tmp/wip/macros’). This file is auto-loaded before `FILE’ (see the synopsis) is loaded, to make the conversion to <i>format</i> possible.</p>
<p>The output is written to one or more files having the extension <i>.format</i>.</p> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlmanpage</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>
