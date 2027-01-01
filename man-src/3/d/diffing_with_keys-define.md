---
title: "Diffing_with_keys.Define(3)"
name: "diffing_with_keys-define"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing_with_keys-define/"
description: "Diffing_with_keys.Define – no description"
---

<p>Diffing_with_keys.Define – no description</p> <h2>Module</h2>
<p>Module Diffing_with_keys.Define</p> <h2>Documentation</h2>
<p>Module <b>Define</b> <br/> : <b>(D : sig end) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;D&quot;</p>
<p><b>sig end</b></p>

<p><i>type diff</i> = <b>(D.left, D.right, D.diff) Diffing_with_keys.mismatch</b></p>

<p><i>type left</i> = <b>D.left Diffing_with_keys.with_pos</b></p>

<p><i>type right</i> = <b>D.right Diffing_with_keys.with_pos</b></p>

<p><i>type composite_change</i> = <b>(D.left, D.right, D.diff) Diffing_with_keys.change</b></p>

<p>Composite changes and patches</p>

<p><i>type patch</i> = <b>composite_change list</b></p>

<p><i>type change</i> = <b>(left, right, unit,</b> <b>diff)</b> <b>Diffing.change</b></p>

<p>Atomic changes</p>

<p><i>module type Parameters =</i> <b>sig end</b></p>

<p><i>module Simple :</i> <b>Parameters -&gt; sig end</b></p>
