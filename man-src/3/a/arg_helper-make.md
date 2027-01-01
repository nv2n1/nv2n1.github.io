---
title: "Arg_helper.Make(3)"
name: "arg_helper-make"
section: "3"
letter: "a"
url: "/docs/linux/man/3-arg_helper-make/"
description: "Arg_helper.Make – no description"
---

<p>Arg_helper.Make – no description</p> <h2>Module</h2>
<p>Module Arg_helper.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(S : sig end) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;S&quot;</p>
<p><b>sig end</b></p>

<p><i>type parsed</i></p>

<p><i>val default</i> : <b>S.Value.t -&gt; parsed</b></p>

<p><i>val set_base_default</i> : <b>S.Value.t -&gt; parsed -&gt; parsed</b></p>

<p><i>val add_base_override</i> : <b>S.Key.t -&gt; S.Value.t -&gt; parsed -&gt; parsed</b></p>

<p><i>val reset_base_overrides</i> : <b>parsed -&gt; parsed</b></p>

<p><i>val set_user_default</i> : <b>S.Value.t -&gt; parsed -&gt; parsed</b></p>

<p><i>val add_user_override</i> : <b>S.Key.t -&gt; S.Value.t -&gt; parsed -&gt; parsed</b></p>

<p><i>val parse</i> : <b>string -&gt; string -&gt; parsed ref -&gt; unit</b></p>

<p><i>type parse_result</i> = <br/> | Ok <br/> | Parse_failed <b>of</b> <b>exn</b></p>

<p><i>val parse_no_error</i> : <b>string -&gt; parsed ref -&gt; parse_result</b></p>

<p><i>val get</i> : <b>key:S.Key.t -&gt; parsed -&gt; S.Value.t</b></p>
