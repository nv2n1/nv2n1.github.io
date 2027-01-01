---
title: "Clflags.Compiler_pass(3)"
name: "clflags-compiler_pass"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clflags-compiler_pass/"
description: "Clflags.Compiler_pass – no description"
---

<p>Clflags.Compiler_pass – no description</p> <h2>Module</h2>
<p>Module Clflags.Compiler_pass</p> <h2>Documentation</h2>
<p>Module <b>Compiler_pass</b> <br/> : <b>sig end</b></p>

<p><i>type t</i> = <br/> | Parsing <br/> | Typing <br/> | Lambda <br/> | Scheduling <br/> | Emit</p>

<p><i>val of_string</i> : <b>string -&gt; t option</b></p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>

<p><i>val is_compilation_pass</i> : <b>t -&gt; bool</b></p>

<p><i>val available_pass_names</i> : <b>filter:(t -&gt; bool) -&gt; native:bool -&gt; string list</b></p>

<p><i>val can_save_ir_after</i> : <b>t -&gt; bool</b></p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><i>val to_output_filename</i> : <b>t -&gt; prefix:string -&gt; string</b></p>

<p><i>val of_input_filename</i> : <b>string -&gt; t option</b></p>
