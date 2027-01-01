---
title: "Printast(3)"
name: "printast"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printast/"
description: "Printast – Raw printer for Parsetree"
---

<p>Printast – Raw printer for Parsetree</p> <h2>Module</h2>
<p>Module Printast</p> <h2>Documentation</h2>
<p>Module <b>Printast</b> <br/> : <b>sig end</b></p>

<p>Raw printer for <b>Parsetree</b></p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val interface</i> : <b>Format.formatter -&gt; Parsetree.signature_item list -&gt; unit</b></p>

<p><i>val implementation</i> : <b>Format.formatter -&gt; Parsetree.structure_item list -&gt; unit</b></p>

<p><i>val top_phrase</i> : <b>Format.formatter -&gt; Parsetree.toplevel_phrase -&gt; unit</b></p>

<p><i>val pattern</i> : <b>int -&gt; Format.formatter -&gt; Parsetree.pattern -&gt; unit</b></p>

<p><i>val expression</i> : <b>int -&gt; Format.formatter -&gt; Parsetree.expression -&gt; unit</b></p>

<p><i>val structure</i> : <b>int -&gt; Format.formatter -&gt; Parsetree.structure -&gt; unit</b></p>

<p><i>val payload</i> : <b>int -&gt; Format.formatter -&gt; Parsetree.payload -&gt; unit</b></p>
