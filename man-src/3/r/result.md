---
title: "result(3)"
name: "result"
section: "3"
letter: "r"
url: "/docs/linux/man/3-result/"
description: "Result – Result values."
---

<p>Result – Result values.</p> <h2>Module</h2>
<p>Module Result</p> <h2>Documentation</h2>
<p>Module <b>Result</b> <br/> : <b>sig end</b></p>

<p>Result values.</p>
<p>Result values handle computation results and errors in an explicit and declarative manner without resorting to exceptions.</p>

<p><b>Since</b> 4.08</p>

 <h3>Results</h3>
<p><i>type</i> <b>('a, 'e)</b> <i>t</i> = <b>('a, 'e) result</b> = <br/> | Ok <b>of</b> <b>'a</b> <br/> | Error <b>of</b> <b>'e</b></p>

<p>The type for result values. Either a value <b>Ok v</b> or an error <b>Error e</b> .</p>

<p><i>val ok</i> : <b>'a -&gt; ('a, 'e) result</b></p>

<p><b>ok v</b> is <b>Ok v</b> .</p>

<p><i>val error</i> : <b>'e -&gt; ('a, 'e) result</b></p>

<p><b>error e</b> is <b>Error e</b> .</p>

<p><i>val value</i> : <b>('a, 'e) result -&gt; default:'a -&gt; 'a</b></p>

<p><b>value r ~default</b> is <b>v</b> if <b>r</b> is <b>Ok v</b> and <b>default</b> otherwise.</p>

<p><i>val get_ok</i> : <b>('a, 'e) result -&gt; 'a</b></p>

<p><b>get_ok r</b> is <b>v</b> if <b>r</b> is <b>Ok v</b> and raise otherwise.</p>

<p><b>Raises Invalid_argument</b> if <b>r</b> is <b>Error _</b> .</p>

<p><i>val get_ok'</i> : <b>('a, string) result -&gt; 'a</b></p>

<p><b>get_ok'</b> is like <b>Result.get_ok</b> but in case of error uses the error message for raising <b>Invalid_argument</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val get_error</i> : <b>('a, 'e) result -&gt; 'e</b></p>

<p><b>get_error r</b> is <b>e</b> if <b>r</b> is <b>Error e</b> and raise otherwise.</p>

<p><b>Raises Invalid_argument</b> if <b>r</b> is <b>Ok _</b> .</p>

<p><i>val error_to_failure</i> : <b>('a, string) result -&gt; 'a</b></p>

<p><b>error_to_failure r</b> is <b>v</b> if <b>r</b> is <b>Ok v</b> and raises <b>Failure e</b> if <b>r</b> is <b>Error e</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val bind</i> : <b>('a, 'e) result -&gt;</b> <b>('a -&gt; ('b, 'e) result) -&gt; ('b, 'e) result</b></p>

<p><b>bind r f</b> is <b>f v</b> if <b>r</b> is <b>Ok v</b> and <b>r</b> if <b>r</b> is <b>Error _</b> .</p>

<p><i>val join</i> : <b>(('a, 'e) result, 'e) result -&gt; ('a, 'e) result</b></p>

<p><b>join rr</b> is <b>r</b> if <b>rr</b> is <b>Ok r</b> and <b>rr</b> if <b>rr</b> is <b>Error _</b> .</p>

<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; ('a, 'e) result -&gt; ('b, 'e) result</b></p>

<p><b>map f r</b> is <b>Ok (f v)</b> if <b>r</b> is <b>Ok v</b> and <b>r</b> if <b>r</b> is <b>Error _</b> .</p>

<p><i>val product</i> : <b>('a, 'e) result -&gt;</b> <b>('b, 'e) result -&gt; ('a * 'b, 'e) result</b></p>

<p><b>product r0 r1</b> is <b>Ok (v0, v1)</b> if <b>r0</b> is <b>Ok v0</b> and <b>r1</b> is <b>Ok v2</b> and otherwise returns the error of <b>r0</b> , if any, or the error of <b>r1</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val map_error</i> : <b>('e -&gt; 'f) -&gt; ('a, 'e) result -&gt; ('a, 'f) result</b></p>

<p><b>map_error f r</b> is <b>Error (f e)</b> if <b>r</b> is <b>Error e</b> and <b>r</b> if <b>r</b> is <b>Ok _</b> .</p>

<p><i>val fold</i> : <b>ok:('a -&gt; 'c) -&gt; error:('e -&gt; 'c) -&gt; ('a, 'e) result -&gt; 'c</b></p>

<p><b>fold ~ok ~error r</b> is <b>ok v</b> if <b>r</b> is <b>Ok v</b> and <b>error e</b> if <b>r</b> is <b>Error e</b> .</p>

<p><i>val retract</i> : <b>('a, 'a) result -&gt; 'a</b></p>

<p><b>retract r</b> is <b>v</b> if <b>r</b> is <b>Ok v</b> or <b>Error v</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; ('a, 'e) result -&gt; unit</b></p>

<p><b>iter f r</b> is <b>f v</b> if <b>r</b> is <b>Ok v</b> and <b>()</b> otherwise.</p>

<p><i>val iter_error</i> : <b>('e -&gt; unit) -&gt; ('a, 'e) result -&gt; unit</b></p>

<p><b>iter_error f r</b> is <b>f e</b> if <b>r</b> is <b>Error e</b> and <b>()</b> otherwise.</p>

 <h3>Predicates and comparisons</h3>
<p><i>val is_ok</i> : <b>('a, 'e) result -&gt; bool</b></p>

<p><b>is_ok r</b> is <b>true</b> if and only if <b>r</b> is <b>Ok _</b> .</p>

<p><i>val is_error</i> : <b>('a, 'e) result -&gt; bool</b></p>

<p><b>is_error r</b> is <b>true</b> if and only if <b>r</b> is <b>Error _</b> .</p>

<p><i>val equal</i> : <b>ok:('a -&gt; 'a -&gt; bool) -&gt;</b> <b>error:('e -&gt; 'e -&gt; bool) -&gt;</b> <b>('a, 'e) result -&gt; ('a, 'e) result -&gt; bool</b></p>

<p><b>equal ~ok ~error r0 r1</b> tests equality of <b>r0</b> and <b>r1</b> using <b>ok</b> and <b>error</b> to respectively compare values wrapped by <b>Ok _</b> and <b>Error _</b> .</p>

<p><i>val compare</i> : <b>ok:('a -&gt; 'a -&gt; int) -&gt;</b> <b>error:('e -&gt; 'e -&gt; int) -&gt;</b> <b>('a, 'e) result -&gt; ('a, 'e) result -&gt; int</b></p>

<p><b>compare ~ok ~error r0 r1</b> totally orders <b>r0</b> and <b>r1</b> using <b>ok</b> and <b>error</b> to respectively compare values wrapped by <b>Ok _</b> and <b>Error _</b> . <b>Ok _</b> values are smaller than <b>Error _</b> values.</p>

 <h3>Converting</h3>
<p><i>val to_option</i> : <b>('a, 'e) result -&gt; 'a option</b></p>

<p><b>to_option r</b> is <b>r</b> as an option, mapping <b>Ok v</b> to <b>Some v</b> and <b>Error _</b> to <b>None</b> .</p>

<p><i>val to_list</i> : <b>('a, 'e) result -&gt; 'a list</b></p>

<p><b>to_list r</b> is <b>[v]</b> if <b>r</b> is <b>Ok v</b> and <b>[]</b> otherwise.</p>

<p><i>val to_seq</i> : <b>('a, 'e) result -&gt; 'a Seq.t</b></p>

<p><b>to_seq r</b> is <b>r</b> as a sequence. <b>Ok v</b> is the singleton sequence containing <b>v</b> and <b>Error _</b> is the empty sequence.</p>

 <h3>Syntax</h3>
<p><i>module Syntax :</i> <b>sig end</b></p>

<p>Binding operators.</p>

<p><b>Since</b> 5.4</p>
