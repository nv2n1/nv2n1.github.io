---
title: "ctags-universal-lang-javascript(7)"
name: "ctags-universal-lang-javascript"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-javascript/"
description: "ctags-lang-javascript – Random notes about tagging JavaScript source code with Universal Ctags"
---

<p>ctags-lang-javascript - Random notes about tagging JavaScript source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+JavaScript ...
ctags ... --language-force=JavaScript ...
ctags ... --map-JavaScript=+.js ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging JavaScript source code.</p> <h2>CLASSES</h2>
<p>ES6 introduced the <b>class</b> keyword, but there is still the original method of defining a function and attaching a <b>prototype</b>. ctags follows the convention that function names that start with a capital letter are class constructors.</p> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New role <b>foreigndecl</b> for <b>function</b> kind</dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7)</p>
