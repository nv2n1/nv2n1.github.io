---
title: "Ocaml_operators(3)"
name: "ocaml_operators"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocaml_operators/"
description: "Ocaml_operators – Precedence level and associativity of operators"
---

<p>Ocaml_operators – Precedence level and associativity of operators</p> <h2>Module</h2>
<p>Module Ocaml_operators</p> <h2>Documentation</h2>
<p>Module <b>Ocaml_operators</b> <br/> : <b>sig end</b></p>

 <h3>Precedence level and associativity of operators</h3>
<p>The following table lists the precedence level of all operator classes from the highest to the lowest precedence. A few other syntactic constructions are also listed as references.</p>

<dl> 
<dt>Associativity</dt> 
<dd>Operator class</dd> 
<dt>-</dt> 
<dd>!.. ~..</dd> 
<dt>-</dt> 
<dd>.() .[] .{}</dd> 
<dt>left</dt> 
<dd>#..</dd> 
<dt>left</dt> 
<dd>function application</dd> 
<dt>-</dt> 
<dd>- -.</dd> 
<dt>right</dt> 
<dd>**.. lsl lsr asr</dd> 
<dt>left</dt> 
<dd>*.. /.. %.. mod land lor lxor</dd> 
<dt>left</dt> 
<dd>+.. -..</dd> 
<dt>right</dt> 
<dd>::</dd> 
<dt>right</dt> 
<dd>@.. ^..</dd> 
<dt>left</dt> 
<dd>=.. &lt;.. &gt;.. |.. &amp;.. $.. !=</dd> 
<dt>right</dt> 
<dd>&amp; &amp;&amp;</dd> 
<dt>right</dt> 
<dd>or ||</dd> 
<dt>-</dt> 
<dd>,</dd> 
<dt>right</dt> 
<dd>&lt;- :=</dd> 
<dt>-</dt> 
<dd>if</dd> 
<dt>right</dt> 
<dd>;       </dd>
</dl>
