---
title: "ctags-universal-lang-lisp(7)"
name: "ctags-universal-lang-lisp"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-lisp/"
description: "ctags-lang-lisp – Random notes about tagging Lisp source code with Universal Ctags"
---

<p>ctags-lang-lisp - Random notes about tagging Lisp source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Lisp ...
ctags ... --language-force=Lisp ...
ctags ... --map-Lisp=+.cl ...
ctags ... --map-Lisp=+.clisp ...
ctags ... --map-Lisp=+.l ...
ctags ... --map-Lisp=+.lisp ...
ctags ... --map-Lisp=+.lsp ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging Lisp source code.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>Add kinds:</dd>
</dl> <ul> <li><b>class</b>,</li> <li><b>generic</b>,</li> <li><b>method</b>,</li> <li><b>parameter</b>,</li> <li><b>struct</b>, and</li> <li><b>type</b>.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Add <b>definer</b> field.</dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1)</p>
