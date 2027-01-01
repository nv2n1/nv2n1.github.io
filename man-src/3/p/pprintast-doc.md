---
title: "Pprintast.Doc(3)"
name: "pprintast-doc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pprintast-doc/"
description: "Pprintast.Doc – Format_doc functions for error messages"
---

<p>Pprintast.Doc – Format_doc functions for error messages</p> <h2>Module</h2>
<p>Module Pprintast.Doc</p> <h2>Documentation</h2>
<p>Module <b>Doc</b> <br/> : <b>sig end</b></p>

<p><b>Format_doc</b> functions for error messages</p>

<p><i>val longident</i> : <b>Longident.t Format_doc.printer</b></p>

<p><i>val constr</i> : <b>Longident.t Format_doc.printer</b></p>

<p><i>val tyvar</i> : <b>string Format_doc.printer</b></p>

<p><i>val nominal_exp</i> : <b>Parsetree.expression -&gt; Format_doc.t option</b></p>
<p>Returns a format document if the expression reads nicely as the subject of a sentence in a error message.</p>
