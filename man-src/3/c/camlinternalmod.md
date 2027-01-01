---
title: "CamlinternalMod(3)"
name: "camlinternalmod"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmod/"
description: "CamlinternalMod – Run-time support for recursive modules."
---

<p>CamlinternalMod – Run-time support for recursive modules.</p> <h2>Module</h2>
<p>Module CamlinternalMod</p> <h2>Documentation</h2>
<p>Module <b>CamlinternalMod</b> <br/> : <b>sig end</b></p>

<p>Run-time support for recursive modules. All functions in this module are for system use only, not for the casual user.</p>

<p><i>type shape</i> = <br/> | Function <br/> | Lazy <br/> | Class <br/> | Module <b>of</b> <b>shape array</b> <br/> | Value <b>of</b> <b>Obj.t</b></p>

<p><i>val init_mod</i> : <b>string * int * int -&gt; shape -&gt; Obj.t</b></p>

<p><i>val update_mod</i> : <b>shape -&gt; Obj.t -&gt; Obj.t -&gt; unit</b></p>
