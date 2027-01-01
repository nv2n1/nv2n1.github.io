---
title: "Weak.Make(3)"
name: "weak-make"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weak-make/"
description: "Weak.Make – Functor building an implementation of the weak hash set structure."
---

<p>Weak.Make – Functor building an implementation of the weak hash set structure.</p> <h2>Module</h2>
<p>Module Weak.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(H : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the weak hash set structure. <b>H.equal</b> can't be the physical equality, since only shallow copies of the elements in the set are given to it.</p>

<p><b>Parameters:</b></p>
<p>&quot;H&quot;</p>
<p><b>Stdlib.Hashtbl.HashedType</b></p>

<p><i>type data</i></p>

<p>The type of the elements stored in the table.</p>

<p><i>type t</i></p>

<p>The type of tables that contain elements of type <b>data</b> . Note that weak hash sets cannot be marshaled using <b>output_value</b> or the functions of the <b>Marshal</b> module.</p>

<p><i>val create</i> : <b>int -&gt; t</b></p>

<p><b>create n</b> creates a new empty weak hash set, of initial size <b>n</b> . The table will grow as needed.</p>

<p><i>val clear</i> : <b>t -&gt; unit</b></p>
<p>Remove all elements from the table.</p>

<p><i>val merge</i> : <b>t -&gt; data -&gt; data</b></p>

<p><b>merge t x</b> returns an instance of <b>x</b> found in <b>t</b> if any, or else adds <b>x</b> to <b>t</b> and return <b>x</b> .</p>

<p><i>val add</i> : <b>t -&gt; data -&gt; unit</b></p>

<p><b>add t x</b> adds <b>x</b> to <b>t</b> . If there is already an instance of <b>x</b> in <b>t</b> , it is unspecified which one will be returned by subsequent calls to <b>find</b> and <b>merge</b> .</p>

<p><i>val remove</i> : <b>t -&gt; data -&gt; unit</b></p>

<p><b>remove t x</b> removes from <b>t</b> one instance of <b>x</b> . Does nothing if there is no instance of <b>x</b> in <b>t</b> .</p>

<p><i>val find</i> : <b>t -&gt; data -&gt; data</b></p>

<p><b>find t x</b> returns an instance of <b>x</b> found in <b>t</b> .</p>

<p><b>Raises Not_found</b> if there is no such element.</p>

<p><i>val find_opt</i> : <b>t -&gt; data -&gt; data option</b></p>

<p><b>find_opt t x</b> returns an instance of <b>x</b> found in <b>t</b> or <b>None</b> if there is no such element.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_all</i> : <b>t -&gt; data -&gt; data list</b></p>

<p><b>find_all t x</b> returns a list of all the instances of <b>x</b> found in <b>t</b> .</p>

<p><i>val mem</i> : <b>t -&gt; data -&gt; bool</b></p>

<p><b>mem t x</b> returns <b>true</b> if there is at least one instance of <b>x</b> in <b>t</b> , false otherwise.</p>

<p><i>val iter</i> : <b>(data -&gt; unit) -&gt; t -&gt; unit</b></p>

<p><b>iter f t</b> calls <b>f</b> on each element of <b>t</b> , in some unspecified order. It is not specified what happens if <b>f</b> tries to change <b>t</b> itself.</p>

<p><i>val fold</i> : <b>(data -&gt; 'acc -&gt; 'acc) -&gt; t -&gt; 'acc -&gt; 'acc</b></p>

<p><b>fold f t init</b> computes <b>(f d1 (... (f dN init)))</b> where <b>d1 ... dN</b> are the elements of <b>t</b> in some unspecified order. It is not specified what happens if <b>f</b> tries to change <b>t</b> itself.</p>

<p><i>val count</i> : <b>t -&gt; int</b></p>
<p>Count the number of elements in the table. <b>count t</b> gives the same result as <b>fold (fun _ n -&gt; n+1) t 0</b> but does not delay the deallocation of the dead elements.</p>

<p><i>val stats</i> : <b>t -&gt; int * int * int * int * int * int</b></p>
<p>Return statistics on the table. The numbers are, in order: table length, number of entries, sum of bucket lengths, smallest bucket length, median bucket length, biggest bucket length.</p>
