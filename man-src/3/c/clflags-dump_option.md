---
title: "Clflags.Dump_option(3)"
name: "clflags-dump_option"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clflags-dump_option/"
description: "Clflags.Dump_option – no description"
---

<p>Clflags.Dump_option – no description</p> <h2>Module</h2>
<p>Module Clflags.Dump_option</p> <h2>Documentation</h2>
<p>Module <b>Dump_option</b> <br/> : <b>sig end</b></p>

<p><i>type t</i> = <br/> | Source <br/> | Parsetree <br/> | Typedtree <br/> | Shape <br/> | Match_comp <br/> | Raw_lambda <br/> | Lambda <br/> | Instr <br/> | Raw_clambda <br/> | Clambda <br/> | Raw_flambda <br/> | Flambda <br/> | Cmm <br/> | Selection <br/> | Combine <br/> | CSE <br/> | Live <br/> | Spill <br/> | Split <br/> | Interf <br/> | Prefer <br/> | Regalloc <br/> | Scheduling <br/> | Linear <br/> | Interval</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><i>val of_string</i> : <b>string -&gt; t option</b></p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>

<p><i>val flag</i> : <b>t -&gt; bool ref</b></p>

<p><i>val available</i> : <b>t -&gt; (unit, string) Result.t</b></p>
