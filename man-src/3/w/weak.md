---
title: "Weak(3)"
name: "weak"
section: "3"
letter: "w"
url: "/docs/linux/man/3-weak/"
description: "Weak – Arrays of weak pointers and hash sets of weak pointers."
---

<p>Weak – Arrays of weak pointers and hash sets of weak pointers.</p> <h2>Module</h2>
<p>Module Weak</p> <h2>Documentation</h2>
<p>Module <b>Weak</b> <br/> : <b>sig end</b></p>

<p>Arrays of weak pointers and hash sets of weak pointers.</p>

 <h3>Low-level functions</h3>
<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>The type of arrays of weak pointers (weak arrays). A weak pointer is a value that the garbage collector may erase whenever the value is not used any more (through normal pointers) by the program. Note that finalisation functions are run before the weak pointers are erased, because the finalisation functions can make values alive again (before 4.03 the finalisation functions were run after).</p>
<p>A weak pointer is said to be full if it points to a value, empty if the value was erased by the GC.</p>
<p>Notes:</p>
<p>-Integers are not allocated and cannot be stored in weak arrays.</p>
<p>-Weak arrays cannot be marshaled using <b>output_value</b> nor the functions of the <b>Marshal</b> module.</p>

<p><i>val create</i> : <b>int -&gt; 'a t</b></p>

<p><b>Weak.create n</b> returns a new weak array of length <b>n</b> . All the pointers are initially empty.</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not comprised between zero and <b>Obj.Ephemeron.max_ephe_length</b> (limits included).</p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><b>Weak.length ar</b> returns the length (number of elements) of <b>ar</b> .</p>

<p><i>val set</i> : <b>'a t -&gt; int -&gt; 'a option -&gt; unit</b></p>

<p><b>Weak.set ar n (Some el)</b> sets the <b>n</b> th cell of <b>ar</b> to be a (full) pointer to <b>el</b> ; <b>Weak.set ar n None</b> sets the <b>n</b> th cell of <b>ar</b> to empty.</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not in the range 0 to <b>Weak.length</b> <b>ar - 1</b> .</p>

<p><i>val get</i> : <b>'a t -&gt; int -&gt; 'a option</b></p>

<p><b>Weak.get ar n</b> returns None if the <b>n</b> th cell of <b>ar</b> is empty, <b>Some x</b> (where <b>x</b> is the value) if it is full.</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not in the range 0 to <b>Weak.length</b> <b>ar - 1</b> .</p>

<p><i>val get_copy</i> : <b>'a t -&gt; int -&gt; 'a option</b></p>

<p><b>Weak.get_copy ar n</b> returns None if the <b>n</b> th cell of <b>ar</b> is empty, <b>Some x</b> (where <b>x</b> is a (shallow) copy of the value) if it is full. In addition to pitfalls with mutable values, the interesting difference with <b>get</b> is that <b>get_copy</b> does not prevent the incremental GC from erasing the value in its current cycle ( <b>get</b> may delay the erasure to the next GC cycle).</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not in the range 0 to <b>Weak.length</b> <b>ar - 1</b> .</p>
<p>If the element is a custom block it is not copied.</p>

<p><i>val check</i> : <b>'a t -&gt; int -&gt; bool</b></p>

<p><b>Weak.check ar n</b> returns <b>true</b> if the <b>n</b> th cell of <b>ar</b> is full, <b>false</b> if it is empty. Note that even if <b>Weak.check ar n</b> returns <b>true</b> , a subsequent <b>Weak.get</b> <b>ar n</b> can return <b>None</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is not in the range 0 to <b>Weak.length</b> <b>ar - 1</b> .</p>

<p><i>val fill</i> : <b>'a t -&gt; int -&gt; int -&gt; 'a option -&gt; unit</b></p>

<p><b>Weak.fill ar ofs len el</b> sets to <b>el</b> all pointers of <b>ar</b> from <b>ofs</b> to <b>ofs + len - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>ofs</b> and <b>len</b> do not designate a valid subarray of <b>ar</b> .</p>

<p><i>val blit</i> : <b>'a t -&gt; int -&gt; 'a t -&gt; int -&gt; int -&gt; unit</b></p>

<p><b>Weak.blit ar1 off1 ar2 off2 len</b> copies <b>len</b> weak pointers from <b>ar1</b> (starting at <b>off1</b> ) to <b>ar2</b> (starting at <b>off2</b> ). It works correctly even if <b>ar1</b> and <b>ar2</b> are the same.</p>

<p><b>Raises Invalid_argument</b> if <b>off1</b> and <b>len</b> do not designate a valid subarray of <b>ar1</b> , or if <b>off2</b> and <b>len</b> do not designate a valid subarray of <b>ar2</b> .</p>

 <h3>Weak hash sets</h3>
<p>A weak hash set is a hashed set of values. Each value may magically disappear from the set when it is not used by the rest of the program any more. This is normally used to share data structures without inducing memory leaks. Weak hash sets are defined on values from a <b>Hashtbl.HashedType</b> module; the <b>equal</b> relation and <b>hash</b> function are taken from that module. We will say that <b>v</b> is an instance of <b>x</b> if <b>equal x v</b> is <b>true</b> .</p>
<p>The <b>equal</b> relation must be able to work on a shallow copy of the values and give the same result as with the values themselves.</p>
<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to weak hash sets are a programming error. Unsynchronized accesses to a weak hash set may lead to an invalid weak hash set state. Thus, concurrent accesses to weak hash sets must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>module type S =</i> <b>sig end</b></p>

<p>The output signature of the functor <b>Weak.Make</b> .</p>

<p><i>module Make :</i> <b>(H : Hashtbl.HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the weak hash set structure. <b>H.equal</b> can't be the physical equality, since only shallow copies of the elements in the set are given to it.</p>
