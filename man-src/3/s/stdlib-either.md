---
title: "Stdlib.Either(3)"
name: "stdlib-either"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-either/"
description: "Stdlib.Either – no description"
---

<p>Stdlib.Either – no description</p> <h2>Module</h2>
<p>Module Stdlib.Either</p> <h2>Documentation</h2>
<p>Module <b>Either</b> <br/> : <b>(module Stdlib__Either)</b></p>

<p><i>type</i> <b>('a, 'b)</b> <i>t</i> = <br/> | Left <b>of</b> <b>'a</b> <br/> | Right <b>of</b> <b>'b</b></p>

<p>A value of <b>('a, 'b) Either.t</b> contains either a value of <b>'a</b> or a value of <b>'b</b></p>

<p><i>val left</i> : <b>'a -&gt; ('a, 'b) t</b></p>

<p><b>left v</b> is <b>Left v</b> .</p>

<p><i>val right</i> : <b>'b -&gt; ('a, 'b) t</b></p>

<p><b>right v</b> is <b>Right v</b> .</p>

<p><i>val is_left</i> : <b>('a, 'b) t -&gt; bool</b></p>

<p><b>is_left (Left v)</b> is <b>true</b> , <b>is_left (Right v)</b> is <b>false</b> .</p>

<p><i>val is_right</i> : <b>('a, 'b) t -&gt; bool</b></p>

<p><b>is_right (Left v)</b> is <b>false</b> , <b>is_right (Right v)</b> is <b>true</b> .</p>

<p><i>val get_left</i> : <b>('a, 'b) t -&gt; 'a</b></p>

<p><b>get_left e</b> is <b>v</b> if <b>e</b> is <b>Left v</b> and raise otherwise.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> if <b>e</b> is <b>Right _</b> .</p>

<p><i>val get_right</i> : <b>('a, 'b) t -&gt; 'b</b></p>

<p><b>get_right e</b> is <b>v</b> if <b>e</b> is <b>Right v</b> and raise otherwise.</p>

<p><b>Since</b> 5.4</p>

<p><b>Raises Invalid_argument</b> if <b>e</b> is <b>Left _</b> .</p>

<p><i>val find_left</i> : <b>('a, 'b) t -&gt; 'a option</b></p>

<p><b>find_left (Left v)</b> is <b>Some v</b> , <b>find_left (Right _)</b> is <b>None</b></p>

<p><i>val find_right</i> : <b>('a, 'b) t -&gt; 'b option</b></p>

<p><b>find_right (Right v)</b> is <b>Some v</b> , <b>find_right (Left _)</b> is <b>None</b></p>

<p><i>val map_left</i> : <b>('a1 -&gt; 'a2) -&gt; ('a1, 'b) t -&gt; ('a2, 'b) t</b></p>

<p><b>map_left f e</b> is <b>Left (f v)</b> if <b>e</b> is <b>Left v</b> and <b>e</b> if <b>e</b> is <b>Right _</b> .</p>

<p><i>val map_right</i> : <b>('b1 -&gt; 'b2) -&gt; ('a, 'b1) t -&gt; ('a, 'b2) t</b></p>

<p><b>map_right f e</b> is <b>Right (f v)</b> if <b>e</b> is <b>Right v</b> and <b>e</b> if <b>e</b> is <b>Left _</b> .</p>

<p><i>val map</i> : <b>left:('a1 -&gt; 'a2) -&gt;</b> <b>right:('b1 -&gt; 'b2) -&gt; ('a1, 'b1) t -&gt; ('a2, 'b2) t</b></p>

<p><b>map ~left ~right (Left v)</b> is <b>Left (left v)</b> , <b>map ~left ~right (Right v)</b> is <b>Right (right v)</b> .</p>

<p><i>val fold</i> : <b>left:('a -&gt; 'c) -&gt; right:('b -&gt; 'c) -&gt; ('a, 'b) t -&gt; 'c</b></p>

<p><b>fold ~left ~right (Left v)</b> is <b>left v</b> , and <b>fold ~left ~right (Right v)</b> is <b>right v</b> .</p>

<p><i>val retract</i> : <b>('a, 'a) t -&gt; 'a</b></p>

<p><b>retract (Left v)</b> is <b>v</b> , and <b>retract (Right v)</b> is <b>v</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val iter</i> : <b>left:('a -&gt; unit) -&gt; right:('b -&gt; unit) -&gt; ('a, 'b) t -&gt; unit</b></p>

<p><b>iter ~left ~right (Left v)</b> is <b>left v</b> , and <b>iter ~left ~right (Right v)</b> is <b>right v</b> .</p>

<p><i>val for_all</i> : <b>left:('a -&gt; bool) -&gt; right:('b -&gt; bool) -&gt; ('a, 'b) t -&gt; bool</b></p>

<p><b>for_all ~left ~right (Left v)</b> is <b>left v</b> , and <b>for_all ~left ~right (Right v)</b> is <b>right v</b> .</p>

<p><i>val equal</i> : <b>left:('a -&gt; 'a -&gt; bool) -&gt;</b> <b>right:('b -&gt; 'b -&gt; bool) -&gt; ('a, 'b) t -&gt; ('a, 'b) t -&gt; bool</b></p>

<p><b>equal ~left ~right e0 e1</b> tests equality of <b>e0</b> and <b>e1</b> using <b>left</b> and <b>right</b> to respectively compare values wrapped by <b>Left _</b> and <b>Right _</b> .</p>

<p><i>val compare</i> : <b>left:('a -&gt; 'a -&gt; int) -&gt;</b> <b>right:('b -&gt; 'b -&gt; int) -&gt; ('a, 'b) t -&gt; ('a, 'b) t -&gt; int</b></p>

<p><b>compare ~left ~right e0 e1</b> totally orders <b>e0</b> and <b>e1</b> using <b>left</b> and <b>right</b> to respectively compare values wrapped by <b>Left _</b> and <b>Right _</b> . <b>Left _</b> values are smaller than <b>Right _</b> values.</p>
