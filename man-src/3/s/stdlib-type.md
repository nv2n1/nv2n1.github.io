---
title: "Stdlib.Type(3)"
name: "stdlib-type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-type/"
description: "Stdlib.Type – no description"
---

<p>Stdlib.Type – no description</p> <h2>Module</h2>
<p>Module Stdlib.Type</p> <h2>Documentation</h2>
<p>Module <b>Type</b> <br/> : <b>(module Stdlib__Type)</b></p>

 <h3>Type equality witness</h3>
<p><i>type</i> <b>(_, _)</b> <i>eq</i> = <br/> | Equal <b>:</b> <b>('a, 'a) eq</b></p>

<p>The purpose of <b>eq</b> is to represent type equalities that may not otherwise be known by the type checker (e.g. because they may depend on dynamic data).</p>
<p>A value of type <b>(a, b) eq</b> represents the fact that types <b>a</b> and <b>b</b> are equal.</p>
<p>If one has a value <b>eq : (a, b) eq</b> that proves types <b>a</b> and <b>b</b> are equal, one can use it to convert a value of type <b>a</b> to a value of type <b>b</b> by pattern matching on <b>Equal</b> :</p>
<pre>      let cast (type a) (type b) (Equal : (a, b) Type.eq) (a : a) : b = a
    
</pre>
<p>At runtime, this function simply returns its second argument unchanged.</p>

 <h3>Type identifiers</h3>
<p><i>module Id :</i> <b>sig end</b></p>

<p>Type identifiers.</p>
<p>A type identifier is a value that denotes a type. Given two type identifiers, they can be tested for <b>Type.Id.provably_equal</b> to prove they denote the same type. Note that:</p>

<p>-Unequal identifiers do not imply unequal types: a given type can be denoted by more than one identifier.</p>
<p>-Type identifiers can be marshalled, but they get a new, distinct, identity on unmarshalling, so the equalities are lost.</p>
<p>See an <b>Type.Id.example</b> of use.</p>
