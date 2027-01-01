---
title: "CamlinternalLazy(3)"
name: "camlinternallazy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternallazy/"
description: "CamlinternalLazy – Run-time support for lazy values."
---

<p>CamlinternalLazy – Run-time support for lazy values.</p> <h2>Module</h2>
<p>Module CamlinternalLazy</p> <h2>Documentation</h2>
<p>Module <b>CamlinternalLazy</b> <br/> : <b>sig end</b></p>

<p>Run-time support for lazy values. All functions in this module are for system use only, not for the casual user.</p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a lazy_t</b></p>

<p><i>exception Undefined</i></p>

<p><i>val force_lazy_block</i> : <b>'a lazy_t -&gt; 'a</b></p>

<p><i>val force_gen</i> : <b>only_val:bool -&gt; 'a lazy_t -&gt; 'a</b></p>

<p><i>val indirect</i> : <b>'a lazy_t -&gt; 'a lazy_t</b></p>
