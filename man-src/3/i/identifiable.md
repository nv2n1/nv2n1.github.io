---
title: "Identifiable(3)"
name: "identifiable"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable/"
description: "Identifiable – Uniform interface for common data structures over various things."
---

<p>Identifiable – Uniform interface for common data structures over various things.</p> <h2>Module</h2>
<p>Module Identifiable</p> <h2>Documentation</h2>
<p>Module <b>Identifiable</b> <br/> : <b>sig end</b></p>

<p>Uniform interface for common data structures over various things.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>module type Thing =</i> <b>sig end</b></p>

<p><i>module Pair :</i> <b>(A : Thing) (B : Thing) -&gt; sig end</b></p>

<p><i>module type Set =</i> <b>sig end</b></p>

<p><i>module type Map =</i> <b>sig end</b></p>

<p><i>module type Tbl =</i> <b>sig end</b></p>

<p><i>module type S =</i> <b>sig end</b></p>

<p><i>module Make :</i> <b>(T : Thing) -&gt; sig end</b></p>
