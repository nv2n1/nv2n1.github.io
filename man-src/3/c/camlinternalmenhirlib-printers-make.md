---
title: "CamlinternalMenhirLib.Printers.Make(3)"
name: "camlinternalmenhirlib-printers-make"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-printers-make/"
description: "CamlinternalMenhirLib.Printers.Make – no description"
---

<p>CamlinternalMenhirLib.Printers.Make – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.Printers.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(I : IncrementalEngine.EVERYTHING) (User : sig end) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;I&quot;</p>
<p><b>CamlinternalMenhirLib.IncrementalEngine.EVERYTHING</b></p>

<p>&quot;User&quot;</p>
<p><b>sig end</b></p>

<p><i>val print_symbols</i> : <b>I.xsymbol list -&gt; unit</b></p>

<p><i>val print_element_as_symbol</i> : <b>I.element -&gt; unit</b></p>

<p><i>val print_stack</i> : <b>'a I.env -&gt; unit</b></p>

<p><i>val print_item</i> : <b>I.item -&gt; unit</b></p>

<p><i>val print_production</i> : <b>I.production -&gt; unit</b></p>

<p><i>val print_current_state</i> : <b>'a I.env -&gt; unit</b></p>

<p><i>val print_env</i> : <b>'a I.env -&gt; unit</b></p>
