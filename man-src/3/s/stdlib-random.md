---
title: "Stdlib.Random(3)"
name: "stdlib-random"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-random/"
description: "Stdlib.Random – no description"
---

<p>Stdlib.Random – no description</p> <h2>Module</h2>
<p>Module Stdlib.Random</p> <h2>Documentation</h2>
<p>Module <b>Random</b> <br/> : <b>(module Stdlib__Random)</b></p>

 <h3>Basic functions</h3>
<p><i>val init</i> : <b>int -&gt; unit</b></p>
<p>Initialize the domain-local generator, using the argument as a seed. The same seed will always yield the same sequence of numbers.</p>

<p><i>val full_init</i> : <b>int array -&gt; unit</b></p>
<p>Same as <b>Random.init</b> but takes more data as seed.</p>

<p><i>val self_init</i> : <b>unit -&gt; unit</b></p>
<p>Initialize the domain-local generator with a random seed chosen in a system-dependent way. If a cryptographically secure pseudorandom number generator is available on the host machine, it is used to provide a highly random initial seed. Otherwise, a less random seed is computed from system parameters (current time, process IDs, domain-local state).</p>

<p><i>val bits</i> : <b>unit -&gt; int</b></p>
<p>Return 30 random bits in a nonnegative integer.</p>

<p><i>val int</i> : <b>int -&gt; int</b></p>

<p><b>Random.int bound</b> returns a random integer between 0 (inclusive) and <b>bound</b> (exclusive). <b>bound</b> must be greater than 0 and less than 2^30.</p>

<p><b>Raises Invalid_argument</b> if <b>bound</b> &lt;= 0 or <b>bound</b> &gt;= 2^30.</p>

<p><i>val full_int</i> : <b>int -&gt; int</b></p>

<p><b>Random.full_int bound</b> returns a random integer between 0 (inclusive) and <b>bound</b> (exclusive). <b>bound</b> may be any positive integer.</p>
<p>If <b>bound</b> is less than 2^31, then <b>Random.full_int bound</b> yields identical output across systems with varying <b>int</b> sizes.</p>
<p>If <b>bound</b> is less than 2^30, then <b>Random.full_int bound</b> is equal to <b>Random.int</b> <b>bound</b> .</p>
<p>If <b>bound</b> is at least 2^30 (on 64-bit systems, or non-standard environments such as JavaScript), then <b>Random.full_int</b> returns a value whereas <b>Random.int</b> raises <b>Invalid_argument</b> .</p>

<p><b>Since</b> 4.13</p>

<p><b>Raises Invalid_argument</b> if <b>bound</b> &lt;= 0.</p>

<p><i>val int_in_range</i> : <b>min:int -&gt; max:int -&gt; int</b></p>

<p><b>Random.int_in_range ~min ~max</b> returns a random integer between <b>min</b> (inclusive) and <b>max</b> (inclusive). Both <b>min</b> and <b>max</b> are allowed to be negative; <b>min</b> must be less than or equal to <b>max</b> .</p>
<p>If both bounds fit in 32-bit signed integers (that is, if -2^31 &lt;= <b>min</b> and <b>max</b> &lt; 2^31), then <b>int_in_range</b> yields identical output across systems with varying <b>int</b> sizes.</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>min &gt; max</b> .</p>

<p><i>val int32</i> : <b>Int32.t -&gt; Int32.t</b></p>

<p><b>Random.int32 bound</b> returns a random integer between 0 (inclusive) and <b>bound</b> (exclusive). <b>bound</b> must be greater than 0.</p>

<p><b>Raises Invalid_argument</b> if <b>bound</b> &lt;= 0.</p>

<p><i>val int32_in_range</i> : <b>min:int32 -&gt; max:int32 -&gt; int32</b></p>

<p><b>Random.int32_in_range ~min ~max</b> returns a random integer between <b>min</b> (inclusive) and <b>max</b> (inclusive). Both <b>min</b> and <b>max</b> are allowed to be negative; <b>min</b> must be less than or equal to <b>max</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>min &gt; max</b> .</p>

<p><i>val nativeint</i> : <b>Nativeint.t -&gt; Nativeint.t</b></p>

<p><b>Random.nativeint bound</b> returns a random integer between 0 (inclusive) and <b>bound</b> (exclusive). <b>bound</b> must be greater than 0.</p>

<p><b>Raises Invalid_argument</b> if <b>bound</b> &lt;= 0.</p>

<p><i>val nativeint_in_range</i> : <b>min:nativeint -&gt; max:nativeint -&gt; nativeint</b></p>

<p><b>Random.nativeint_in_range ~min ~max</b> returns a random integer between <b>min</b> (inclusive) and <b>max</b> (inclusive). Both <b>min</b> and <b>max</b> are allowed to be negative; <b>min</b> must be less than or equal to <b>max</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>min &gt; max</b> .</p>

<p><i>val int64</i> : <b>Int64.t -&gt; Int64.t</b></p>

<p><b>Random.int64 bound</b> returns a random integer between 0 (inclusive) and <b>bound</b> (exclusive). <b>bound</b> must be greater than 0.</p>

<p><b>Raises Invalid_argument</b> if <b>bound</b> &lt;= 0.</p>

<p><i>val int64_in_range</i> : <b>min:int64 -&gt; max:int64 -&gt; int64</b></p>

<p><b>Random.int64_in_range ~min ~max</b> returns a random integer between <b>min</b> (inclusive) and <b>max</b> (inclusive). Both <b>min</b> and <b>max</b> are allowed to be negative; <b>min</b> must be less than or equal to <b>max</b> .</p>

<p><b>Since</b> 5.2</p>

<p><b>Raises Invalid_argument</b> if <b>min &gt; max</b> .</p>

<p><i>val float</i> : <b>float -&gt; float</b></p>

<p><b>Random.float bound</b> returns a random floating-point number between 0 and <b>bound</b> (inclusive). If <b>bound</b> is negative, the result is negative or zero. If <b>bound</b> is 0, the result is 0.</p>

<p><i>val bool</i> : <b>unit -&gt; bool</b></p>

<p><b>Random.bool ()</b> returns <b>true</b> or <b>false</b> with probability 0.5 each.</p>

<p><i>val bits32</i> : <b>unit -&gt; Int32.t</b></p>

<p><b>Random.bits32 ()</b> returns 32 random bits as an integer between <b>Int32.min_int</b> and <b>Int32.max_int</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val bits64</i> : <b>unit -&gt; Int64.t</b></p>

<p><b>Random.bits64 ()</b> returns 64 random bits as an integer between <b>Int64.min_int</b> and <b>Int64.max_int</b> .</p>

<p><b>Since</b> 4.14</p>

<p><i>val nativebits</i> : <b>unit -&gt; Nativeint.t</b></p>

<p><b>Random.nativebits ()</b> returns 32 or 64 random bits (depending on the bit width of the platform) as an integer between <b>Nativeint.min_int</b> and <b>Nativeint.max_int</b> .</p>

<p><b>Since</b> 4.14</p>

 <h3>Advanced functions</h3>
<p>The functions from module <b>Random.State</b> manipulate the current state of the random generator explicitly. This allows using one or several deterministic PRNGs, even in a multi-threaded program, without interference from other parts of the program.</p>
<p><i>module State :</i> <b>sig end</b></p>

<p><i>val get_state</i> : <b>unit -&gt; State.t</b></p>

<p><b>get_state()</b> returns a fresh copy of the current state of the domain-local generator (which is used by the basic functions).</p>

<p><i>val set_state</i> : <b>State.t -&gt; unit</b></p>

<p><b>set_state s</b> updates the current state of the domain-local generator (which is used by the basic functions) by copying the state <b>s</b> into it.</p>

<p><i>val split</i> : <b>unit -&gt; State.t</b></p>
<p>Draw a fresh PRNG state from the current state of the domain-local generator used by the default functions. (The state of the domain-local generator is modified.) See <b>Random.State.split</b> .</p>

<p><b>Since</b> 5.0</p>
