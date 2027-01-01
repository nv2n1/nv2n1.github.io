---
title: "Clflags.Int_arg_helper(3)"
name: "clflags-int_arg_helper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clflags-int_arg_helper/"
description: "Clflags.Int_arg_helper – Optimization parameters represented as ints indexed by round number."
---

<p>Clflags.Int_arg_helper – Optimization parameters represented as ints indexed by round number.</p> <h2>Module</h2>
<p>Module Clflags.Int_arg_helper</p> <h2>Documentation</h2>
<p>Module <b>Int_arg_helper</b> <br/> : <b>sig end</b></p>

<p>Optimization parameters represented as ints indexed by round number.</p>

<p><i>type parsed</i></p>

<p><i>val parse</i> : <b>string -&gt; string -&gt; parsed ref -&gt; unit</b></p>

<p><i>type parse_result</i> = <br/> | Ok <br/> | Parse_failed <b>of</b> <b>exn</b></p>

<p><i>val parse_no_error</i> : <b>string -&gt;</b> <b>parsed ref -&gt;</b> <b>parse_result</b></p>

<p><i>val get</i> : <b>key:int -&gt; parsed -&gt; int</b></p>
