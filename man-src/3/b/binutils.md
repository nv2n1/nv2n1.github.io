---
title: "Binutils(3)"
name: "binutils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-binutils/"
description: "Binutils – no description"
---

<p>Binutils – no description</p> <h2>Module</h2>
<p>Module Binutils</p> <h2>Documentation</h2>
<p>Module <b>Binutils</b> <br/> : <b>sig end</b></p>

<p><i>type error</i> = <br/> | Truncated_file <br/> | Unrecognized <b>of</b> <b>string</b> <br/> | Unsupported <b>of</b> <b>string * int64</b> <br/> | Out_of_range <b>of</b> <b>string</b></p>

<p><i>val error_to_string</i> : <b>error -&gt; string</b></p>

<p><i>type t</i></p>

<p><i>val read</i> : <b>string -&gt; (t, error) Result.t</b></p>

<p><i>val defines_symbol</i> : <b>t -&gt; string -&gt; bool</b></p>

<p><i>val symbol_offset</i> : <b>t -&gt; string -&gt; int64 option</b></p>
