---
title: "Stdlib.Lazy(3)"
name: "stdlib-lazy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-lazy/"
description: "Stdlib.Lazy – no description"
---

<p>Stdlib.Lazy – no description</p> <h2>Module</h2>
<p>Module Stdlib.Lazy</p> <h2>Documentation</h2>
<p>Module <b>Lazy</b> <br/> : <b>(module Stdlib__Lazy)</b></p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a CamlinternalLazy.t</b></p>

<p>A value of type <b>'a Lazy.t</b> is a deferred computation, called a suspension, that has a result of type <b>'a</b> . The special expression syntax <b>lazy (expr)</b> makes a suspension of the computation of <b>expr</b> , without computing <b>expr</b> itself yet. &quot;Forcing&quot; the suspension will then compute <b>expr</b> and return its result. Matching a suspension with the special pattern syntax <b>lazy(pattern)</b> also computes the underlying expression and tries to bind it to <b>pattern</b> :</p>

<pre>      let lazy_option_map f x =
      match x with
      | lazy (Some x) -&gt; Some (Lazy.force f x)
      | _ -&gt; None
    
</pre>
<p>Note: If lazy patterns appear in multiple cases in a pattern-matching, lazy expressions may be forced even outside of the case ultimately selected by the pattern matching. In the example above, the suspension <b>x</b> is always computed.</p>
<p>Note: <b>lazy_t</b> is the built-in type constructor used by the compiler for the <b>lazy</b> keyword. You should not use it directly. Always use <b>Lazy.t</b> instead.</p>
<p>Note: <b>Lazy.force</b> is not concurrency-safe. If you use this module with multiple fibers, systhreads or domains, then you will need to add some locks. The module however ensures memory-safety, and hence, concurrently accessing this module will not lead to a crash but the behaviour is unspecified.</p>
<p>Note: if the program is compiled with the <b>-rectypes</b> option, ill-founded recursive definitions of the form <b>let rec x = lazy x</b> or <b>let rec x = lazy(lazy(...(lazy x)))</b> are accepted by the type-checker and lead, when forced, to ill-formed values that trigger infinite loops in the garbage collector and other parts of the run-time system. Without the <b>-rectypes</b> option, such ill-founded recursive definitions are rejected by the type-checker.</p>

<p><i>exception Undefined</i></p>

<p>Raised when forcing a suspension concurrently from multiple fibers, systhreads or domains, or when the suspension tries to force itself recursively.</p>

<p><i>val force</i> : <b>'a t -&gt; 'a</b></p>

<p><b>force x</b> forces the suspension <b>x</b> and returns its result. If <b>x</b> has already been forced, <b>Lazy.force x</b> returns the same value again without recomputing it. If it raised an exception, the same exception is raised again.</p>

<p><b>Raises Undefined</b> (see <b>Lazy.Undefined</b> ).</p>

 <h3>Iterators</h3>
<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>map f x</b> returns a suspension that, when forced, forces <b>x</b> and applies <b>f</b> to its value.</p>
<p>It is equivalent to <b>lazy (f (Lazy.force x))</b> .</p>

<p><b>Since</b> 4.13</p>

 <h3>Reasoning on already-forced suspensions</h3>
<p><i>val is_val</i> : <b>'a t -&gt; bool</b></p>

<p><b>is_val x</b> returns <b>true</b> if <b>x</b> has already been forced and did not raise an exception.</p>

<p><b>Since</b> 4.00</p>

<p><i>val from_val</i> : <b>'a -&gt; 'a t</b></p>

<p><b>from_val v</b> evaluates <b>v</b> first (as any function would) and returns an already-forced suspension of its result. It is the same as <b>let x = v in lazy x</b> , but uses dynamic tests to optimize suspension creation in some cases.</p>

<p><b>Since</b> 4.00</p>

<p><i>val map_val</i> : <b>('a -&gt; 'b) -&gt; 'a t -&gt; 'b t</b></p>

<p><b>map_val f x</b> applies <b>f</b> directly if <b>x</b> is already forced, otherwise it behaves as <b>map f x</b> .</p>
<p>When <b>x</b> is already forced, this behavior saves the construction of a suspension, but on the other hand it performs more work eagerly that may not be useful if you never force the function result.</p>
<p>If <b>f</b> raises an exception, it will be raised immediately when <b>is_val x</b> , or raised only when forcing the thunk otherwise.</p>
<p>If <b>map_val f x</b> does not raise an exception, then <b>is_val (map_val f x)</b> is equal to <b>is_val x</b> .</p>

<p><b>Since</b> 4.13</p>

 <h3>Advanced</h3>
<p>The following definitions are for advanced uses only; they require familiarity with the lazy compilation scheme to be used appropriately.</p>
<p><i>val from_fun</i> : <b>(unit -&gt; 'a) -&gt; 'a t</b></p>

<p><b>from_fun f</b> is the same as <b>lazy (f ())</b> but slightly more efficient.</p>
<p>It should only be used if the function <b>f</b> is already defined. In particular it is always less efficient to write <b>from_fun (fun () -&gt; expr)</b> than <b>lazy expr</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>val force_val</i> : <b>'a t -&gt; 'a</b></p>

<p><b>force_val x</b> forces the suspension <b>x</b> and returns its result. If <b>x</b> has already been forced, <b>force_val x</b> returns the same value again without recomputing it.</p>
<p>If the computation of <b>x</b> raises an exception, it is unspecified whether <b>force_val x</b> raises the same exception or <b>Lazy.Undefined</b> .</p>

<p><b>Raises Undefined</b> if the forcing of <b>x</b> tries to force <b>x</b> itself recursively.</p>

<p><b>Raises Undefined</b> (see <b>Lazy.Undefined</b> ).</p>
