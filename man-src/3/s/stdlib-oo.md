---
title: "Stdlib.Oo(3)"
name: "stdlib-oo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-oo/"
description: "Stdlib.Oo – no description"
---

<p>Stdlib.Oo – no description</p> <h2>Module</h2>
<p>Module Stdlib.Oo</p> <h2>Documentation</h2>
<p>Module <b>Oo</b> <br/> : <b>(module Stdlib__Oo)</b></p>

<p><i>val copy</i> : <b>(&lt; .. &gt; as 'a) -&gt; 'a</b></p>

<p><b>Oo.copy o</b> returns a copy of object <b>o</b> , that is a fresh object with the same methods and instance variables as <b>o</b> .</p>

<p><b>Alert unsynchronized_access.</b> Unsynchronized accesses to mutable objects are a programming error.</p>

<p><i>val id</i> : <b>&lt; .. &gt; -&gt; int</b></p>
<p>Return an integer identifying this object, unique for the current execution of the program. The generic comparison and hashing functions are based on this integer. When an object is obtained by unmarshaling, the id is refreshed, and thus different from the original object. As a consequence, the internal invariants of data structures such as hash table or sets containing objects are broken after unmarshaling the data structures.</p>
