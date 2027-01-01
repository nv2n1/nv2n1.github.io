---
title: "Random.State(3)"
name: "random-state"
section: "3"
letter: "r"
url: "/docs/linux/man/3-random-state/"
description: "Random.State – no description"
---

<p>Random.State – no description</p> <h2>Module</h2>
<p>Module Random.State</p> <h2>Documentation</h2>
<p>Module <b>State</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>The type of PRNG states.</p>

<p><i>val make</i> : <b>int array -&gt; t</b></p>
<p>Create a new state and initialize it with the given seed.</p>

<p><i>val make_self_init</i> : <b>unit -&gt; t</b></p>
<p>Create a new state and initialize it with a random seed chosen in a system-dependent way. The seed is obtained as described in <b>Random.self_init</b> .</p>

<p><i>val copy</i> : <b>t -&gt; t</b></p>
<p>Return a copy of the given state.</p>

<p><i>val bits</i> : <b>t -&gt; int</b></p>

<p><i>val int</i> : <b>t -&gt; int -&gt; int</b></p>

<p><i>val full_int</i> : <b>t -&gt; int -&gt; int</b></p>

<p><i>val int_in_range</i> : <b>t -&gt; min:int -&gt; max:int -&gt; int</b></p>

<p><i>val int32</i> : <b>t -&gt; Int32.t -&gt; Int32.t</b></p>

<p><i>val int32_in_range</i> : <b>t -&gt; min:int32 -&gt; max:int32 -&gt; int32</b></p>

<p><i>val nativeint</i> : <b>t -&gt; Nativeint.t -&gt; Nativeint.t</b></p>

<p><i>val nativeint_in_range</i> : <b>t -&gt; min:nativeint -&gt; max:nativeint -&gt; nativeint</b></p>

<p><i>val int64</i> : <b>t -&gt; Int64.t -&gt; Int64.t</b></p>

<p><i>val int64_in_range</i> : <b>t -&gt; min:int64 -&gt; max:int64 -&gt; int64</b></p>

<p><i>val float</i> : <b>t -&gt; float -&gt; float</b></p>

<p><i>val bool</i> : <b>t -&gt; bool</b></p>

<p><i>val bits32</i> : <b>t -&gt; Int32.t</b></p>

<p><i>val bits64</i> : <b>t -&gt; Int64.t</b></p>

<p><i>val nativebits</i> : <b>t -&gt; Nativeint.t</b></p>
<p>These functions are the same as the basic functions, except that they use (and update) the given PRNG state instead of the default one.</p>

<p><i>val split</i> : <b>t -&gt; t</b></p>
<p>Draw a fresh PRNG state from the given PRNG state. (The given PRNG state is modified.) The new PRNG is statistically independent from the given PRNG. Data can be drawn from both PRNGs, in any order, without risk of correlation. Both PRNGs can be split later, arbitrarily many times.</p>

<p><b>Since</b> 5.0</p>

<p><i>val to_binary_string</i> : <b>t -&gt; string</b></p>
<p>Serializes the PRNG state into an immutable sequence of bytes. See <b>Random.State.of_binary_string</b> for deserialization.</p>
<p>The <b>string</b> type is intended here for serialization only, the encoding is not human-readable and may not be printable.</p>
<p>Note that the serialization format may differ across OCaml versions.</p>

<p><b>Since</b> 5.1</p>

<p><i>val of_binary_string</i> : <b>string -&gt; t</b></p>
<p>Deserializes a byte sequence obtained by calling <b>Random.State.to_binary_string</b> . The resulting PRNG state will produce the same random numbers as the state that was passed as input to <b>Random.State.to_binary_string</b> .</p>

<p><b>Since</b> 5.1</p>

<p><b>Raises Failure</b> if the input is not in the expected format.</p>
<p>Note that the serialization format may differ across OCaml versions.</p>
<p>Unlike the functions provided by the <b>Marshal</b> module, this function either produces a valid state or fails cleanly with a <b>Failure</b> exception. It can be safely used on user-provided, untrusted inputs.</p>
