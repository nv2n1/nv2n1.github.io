---
title: "Diffing.Define(3)"
name: "diffing-define"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing-define/"
description: "Diffing.Define – Define(Defs) creates the diffing types from the types defined in Defs and the functors that need to be instantatied with the diffing algorithm parameters"
---

<p>Diffing.Define – Define(Defs) creates the diffing types from the types defined in Defs and the functors that need to be instantatied with the diffing algorithm parameters</p> <h2>Module</h2>
<p>Module Diffing.Define</p> <h2>Documentation</h2>
<p>Module <b>Define</b> <br/> : <b>(D : Defs) -&gt; sig end</b></p>

<p><b>Define(Defs)</b> creates the diffing types from the types defined in <b>Defs</b> and the functors that need to be instantatied with the diffing algorithm parameters</p>

<p><b>Parameters:</b></p>
<p>&quot;D&quot;</p>
<p><b>Diffing.Defs</b></p>

<p><i>type change</i> = <b>(D.left, D.right, D.eq, D.diff) Diffing.change</b></p>

<p>The type of potential changes on a list.</p>

<p><i>type patch</i> = <b>change list</b></p>

<p>A patch is an ordered list of changes.</p>

<p><i>module type Parameters =</i> <b>sig end</b></p>

<p><i>module type S =</i> <b>sig end</b></p>

<p><i>module Simple :</i> <b>sig end -&gt; S</b></p>

<p><i>module Left_variadic :</i> <b>sig end -&gt; S</b></p>

 <h3>Variadic diffing</h3>
<p>Variadic diffing allows to expand the lists being diffed during diffing. in one specific direction.</p>

<p><i>module Right_variadic :</i> <b>sig end -&gt; S</b></p>
