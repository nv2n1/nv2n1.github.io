---
title: "Stdlib.Callback(3)"
name: "stdlib-callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-callback/"
description: "Stdlib.Callback – no description"
---

<p>Stdlib.Callback – no description</p> <h2>Module</h2>
<p>Module Stdlib.Callback</p> <h2>Documentation</h2>
<p>Module <b>Callback</b> <br/> : <b>(module Stdlib__Callback)</b></p>

<p><i>val register</i> : <b>string -&gt; 'a -&gt; unit</b></p>

<p><b>Callback.register n v</b> registers the value <b>v</b> under the name <b>n</b> . C code can later retrieve a handle to <b>v</b> by calling <b>caml_named_value(n)</b> .</p>

<p><i>val register_exception</i> : <b>string -&gt; exn -&gt; unit</b></p>

<p><b>Callback.register_exception n exn</b> registers the exception contained in the exception value <b>exn</b> under the name <b>n</b> . C code can later retrieve a handle to the exception by calling <b>caml_named_value(n)</b> . The exception value thus obtained is suitable for passing as first argument to <b>raise_constant</b> or <b>raise_with_arg</b> .</p>
