---
title: "Fun(3)"
name: "fun"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fun/"
description: "Fun – Function manipulation."
---

<p>Fun – Function manipulation.</p> <h2>Module</h2>
<p>Module Fun</p> <h2>Documentation</h2>
<p>Module <b>Fun</b> <br/> : <b>sig end</b></p>

<p>Function manipulation.</p>
<p>See <b>Fun.examples</b> below.</p>

<p><b>Since</b> 4.08</p>

 <h3>Combinators</h3>
<p><i>val id</i> : <b>'a -&gt; 'a</b></p>

<p><b>id</b> is the identity function. For any argument <b>x</b> , <b>id x</b> is <b>x</b> .</p>

<p><i>val const</i> : <b>'a -&gt; 'b -&gt; 'a</b></p>

<p><b>const c</b> is a function that always returns the value <b>c</b> . For any argument <b>x</b> , <b>(const c) x</b> is <b>c</b> .</p>

<p><i>val compose</i> : <b>('b -&gt; 'c) -&gt; ('a -&gt; 'b) -&gt; 'a -&gt; 'c</b></p>

<p><b>compose f g</b> is a function composition of applying <b>g</b> then <b>f</b> . For any arguments <b>f</b> , <b>g</b> , and <b>x</b> , <b>compose f g x</b> is <b>f (g x)</b> .</p>

<p><b>Since</b> 5.2</p>

<p><i>val flip</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt; 'b -&gt; 'a -&gt; 'c</b></p>

<p><b>flip f</b> reverses the argument order of the binary function <b>f</b> . For any arguments <b>x</b> and <b>y</b> , <b>(flip f) x y</b> is <b>f y x</b> .</p>

<p><i>val negate</i> : <b>('a -&gt; bool) -&gt; 'a -&gt; bool</b></p>

<p><b>negate p</b> is the negation of the predicate function <b>p</b> . For any argument <b>x</b> , <b>(negate p) x</b> is <b>not (p x)</b> .</p>

 <h3>Exception handling</h3>
<p><i>val protect</i> : <b>finally:(unit -&gt; unit) -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>protect ~finally work</b> invokes <b>work ()</b> and then <b>finally ()</b> before <b>work ()</b> returns with its value or an exception. In the latter case the exception is re-raised after <b>finally ()</b> . If <b>finally ()</b> raises an exception, then the exception <b>Fun.Finally_raised</b> is raised instead.</p>

<p><b>protect</b> can be used to enforce local invariants whether <b>work ()</b> returns normally or raises an exception. However, it does not protect against unexpected exceptions raised inside <b>finally ()</b> such as <b>Out_of_memory</b> , <b>Stack_overflow</b> , or asynchronous exceptions raised by signal handlers (e.g. <b>Sys.Break</b> ).</p>
<p>Note: It is a programming error if other kinds of exceptions are raised by <b>finally</b> , as any exception raised in <b>work ()</b> will be lost in the event of a <b>Fun.Finally_raised</b> exception. Therefore, one should make sure to handle those inside the finally.</p>

<p><i>exception Finally_raised</i> <b>of</b> <b>exn</b></p>

<p><b>Finally_raised exn</b> is raised by <b>protect ~finally work</b> when <b>finally</b> raises an exception <b>exn</b> . This exception denotes either an unexpected exception or a programming error. As a general rule, one should not catch a <b>Finally_raised</b> exception except as part of a catch-all handler.</p>

 <h3>Examples</h3> <h3>Combinators</h3>
<p><b>Fun.combinators</b> provide a lightweight and sometimes more readable way to create anonymous functions, best used as short-lived arguments rather than standalone definitions. The examples below will demonstrate this mainly with the <b>List</b> module.</p>
 <h3>[id]</h3>
<p><b>List.init</b> with the index itself</p>
<pre>  # List.init 3 Fun.id;;
  - : int list = [0; 1; 2]
</pre>
<p>Using <b>List.filter_map</b> on an <b>int option list</b> to filter out <b>Option.t.None</b> elements</p>
<pre>  # List.filter_map Fun.id [None; Some 2; Some 3; None; Some 5];;
  - : int list = [2; 3; 5]
</pre>
<p>Conditionally dispatching functions of type <b>foo -&gt; foo</b> or taking them as arguments is another place where <b>id</b> may be useful. Consider a primitive logging function which prints a string but gives its user the option to preformat the string before printing, e.g. to insert a time-stamp</p>
<pre>  let log ?(preformat : string -&gt; string = Fun.id) message =
    print_endline (preformat message)
</pre>
<p>Whenever we may build up closures, <b>id</b> is often used for the base-case as a no-op. Consider a function which chains a list of unary functions:</p>
<pre>  let rec chain = function
    | [] -&gt; Fun.id
    | f :: fs -&gt; fun x -&gt; f (chain fs x)
</pre>
 <h3>[const]</h3>
<p><b>List.init</b> a list of zeros</p>
<pre>  # List.init 3 (Fun.const 0);;
  - : int list = [0; 0; 0]
</pre>
<p>An allow-all predicate that could be passed to any filtering function e.g. <b>List.filter</b> to disable filtration and get back all values</p>
<pre>  # List.filter (Fun.const true) [1; 2; 3];;
  - : int list = [1; 2; 3]
</pre>
<p>Note that applying <b>const (...)</b> evaluates the expression <b>(...)</b> once, and returns a function that only has the result of this evaluation. To demonstrate this, consider if <b>(...)</b> was a call to <b>Random.bool</b> <b>()</b> :</p>

<p><b>List.init n (Fun.const (Random.bool()))</b> for any <b>n &gt; 0</b> will have exactly two possible outcomes,</p>
<p>- <b>[true; true; ...; true]</b></p>

<p>- <b>[false; false; ...; false]</b></p>
<p>whereas <b>List.init n (fun _ -&gt; Random.bool())</b> will have 2^n possible outcomes, because the randomness effect is performed with every element.</p>
<p>For more real-world uses, consider <b>String.spellcheck</b> with a constant max distance of 2, instead of the default variable max distance</p>
<pre>  let spellcheck known_words word =
    let dict_iter yield = List.iter yield known_words in
    String.spellcheck ~max_dist:(Fun.const 2) dict_iter word
</pre>
 <h3>[flip]</h3>
<p>Useing <b>flip</b> to reverse the comparator passed to <b>List.sort</b> , which sorts in the opposite order</p>
<pre>  # List.sort (Fun.flip Int.compare) [5; 3; 9; 0; 1; 6; 8];;
  - : int list = [9; 8; 6; 5; 3; 1; 0]
</pre>
<p>Reversing a list by accumulating a new list using <b>List.fold_left</b> , which expects the accumulator to be the first argument of the function passed to it. We pass <b>List.cons</b> which has the list as the second argument, so <b>flip</b> is useful here</p>
<pre>  # List.fold_left (Fun.flip List.cons) [] [1; 2; 3];;
  - : int list = [3; 2; 1]
</pre>
<p>Interestingly, <b>flip</b> can work with functions that aren't binary, by flipping the first two arguments and leaving the rest in order. This is because a function that takes <b>n+2</b> arguments is, conceptually, a binary function which returns a function that takes <b>n</b> arguments. Given a function <b>f : a -&gt; b -&gt; c -&gt; d</b> :</p>
<p>- <b>flip f</b> will have type <b>b -&gt; a -&gt; c -&gt; d</b></p>

<p>- <b>fun x -&gt; flip (f x)</b> will have type <b>a -&gt; c -&gt; b -&gt; d</b></p>
<p>Using <b>flip</b> with non-binary functions like this is discouraged, for its negative impact on readability and reasoning.</p>
 <h3>[negate]</h3>
<p>Mainly used for reversing a predicate in a function which expects one, like <b>List.find_all</b> and similar functions</p>
<p>Finding all lists which are not empty using <b>List.is_empty</b></p>

<pre>  # List.find_all (Fun.negate List.is_empty) [[0]; [1; 2; 3]; []; [4; 5]];;
  - : int list list = [[0]; [1; 2; 3]; [4; 5]]
</pre>
<p>From a given list of paths, finding all paths which are not occupied using <b>Sys.file_exists</b></p>

<pre>  # List.find_all (Fun.negate Sys.file_exists);;
  - : string list -&gt; string list = &lt;fun&gt;
</pre>
 <h3>[compose]</h3>
<p><b>List.map</b> on pair elements with a function on the second element</p>
<pre>  # List.map (Fun.compose String.length snd) [1, &quot;one&quot;; 2, &quot;two&quot;; 3, &quot;three&quot;];;
  - : int list = [3; 3; 5]
</pre>
<p>A potential implementation of <b>Fun.negate</b></p>

<pre>  let negate f = Fun.compose not f
</pre>
<p>From the <b>Fun.hid</b> , <b>compose</b> could have been used in the recursive branch</p>
<pre>  let rec chain = function
    | [] -&gt; Fun.id
    | f :: fs -&gt; Fun.compose f (chain fs)
</pre><p>Or even more concisely</p><pre>  let chain fs = List.fold_right Fun.compose fs Fun.id
</pre>
<p>From the <b>Fun.hflip</b> , <b>compose</b> and <b>flip</b> could be used to condense the function definition so it becomes</p>
<pre>  # Fun.compose
      (String.spellcheck ~max_dist:(Fun.const 2))
      (Fun.flip List.iter)
    ;;
  - : string list -&gt; string -&gt; string list = &lt;fun&gt;
</pre>
<p>As can be seen here, this heavily impacts readability and the ability to reason about the function. Both <b>String.spellcheck</b> and <b>Fun.flip</b> are not unary, so there is a non-trivial interaction with partial-application in this definition.</p>
<p>Heavy use of these combinators in OCaml is generally discouraged, not only because they can quickly impact readability and reasoning, but also because the produced functions are often in value form, thus subject to the Value Restriction (see the manual section 6.1.2).</p>
