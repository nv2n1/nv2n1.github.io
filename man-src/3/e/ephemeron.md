---
title: "Ephemeron(3)"
name: "ephemeron"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ephemeron/"
description: "Ephemeron – Ephemerons and weak hash tables."
---

<p>Ephemeron – Ephemerons and weak hash tables.</p> <h2>Module</h2>
<p>Module Ephemeron</p> <h2>Documentation</h2>
<p>Module <b>Ephemeron</b> <br/> : <b>sig end</b></p>

<p>Ephemerons and weak hash tables.</p>
<p>Ephemerons and weak hash tables are useful when one wants to cache or memorize the computation of a function, as long as the arguments and the function are used, without creating memory leaks by continuously keeping old computation results that are not useful anymore because one argument or the function is freed. An implementation using <b>Hashtbl.t</b> is not suitable because all associations would keep the arguments and the result in memory.</p>
<p>Ephemerons can also be used for &quot;adding&quot; a field to an arbitrary boxed OCaml value: you can attach some information to a value created by an external library without memory leaks.</p>
<p>Ephemerons hold some keys and one or no data. They are all boxed OCaml values. The keys of an ephemeron have the same behavior as weak pointers according to the garbage collector. In fact OCaml weak pointers are implemented as ephemerons without data.</p>
<p>The keys and data of an ephemeron are said to be full if they point to a value, or empty if the value has never been set, has been unset, or was erased by the GC. In the function that accesses the keys or data these two states are represented by the <b>option</b> type.</p>
<p>The data is considered by the garbage collector alive if all the full keys are alive and if the ephemeron is alive. When one of the keys is not considered alive anymore by the GC, the data is emptied from the ephemeron. The data could be alive for another reason and in that case the GC will not free it, but the ephemeron will not hold the data anymore.</p>
<p>The ephemerons complicate the notion of liveness of values, because it is not anymore an equivalence with the reachability from root value by usual pointers (not weak and not ephemerons). With ephemerons the notion of liveness is constructed by the least fixpoint of: A value is alive if:</p>
<p>-it is a root value</p>
<p>-it is reachable from alive value by usual pointers</p>
<p>-it is the data of an alive ephemeron with all its full keys alive</p>
<p>Notes:</p>
<p>-All the types defined in this module cannot be marshaled using <b>output_value</b> or the functions of the <b>Marshal</b> module.</p>
<p>Ephemerons are defined in a language agnostic way in this paper: B. Hayes, Ephemerons: A New Finalization Mechanism, OOPSLA'97</p>

<p><b>Since</b> 4.03</p>

<p><b>Alert unsynchronized_access.</b> Unsynchronized accesses to weak hash tables are a programming error.</p>

<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a weak hash table may lead to an invalid weak hash table state. Thus, concurrent accesses to a weak hash table must be synchronized (for instance with a <b>Mutex.t</b> ).</p>
<p><i>module type S =</i> <b>sig end</b></p>

<p>The output signature of the functors <b>Ephemeron.K1.Make</b> and <b>Ephemeron.K2.Make</b> . These hash tables are weak in the keys. If all the keys of a binding are alive the binding is kept, but if one of the keys of the binding is dead then the binding is removed.</p>

<p><i>module type SeededS =</i> <b>sig end</b></p>

<p>The output signature of the functors <b>Ephemeron.K1.MakeSeeded</b> and <b>Ephemeron.K2.MakeSeeded</b> .</p>

<p><i>module K1 :</i> <b>sig end</b></p>

<p>Ephemerons with one key.</p>

<p><i>module K2 :</i> <b>sig end</b></p>

<p>Ephemerons with two keys.</p>

<p><i>module Kn :</i> <b>sig end</b></p>

<p>Ephemerons with arbitrary number of keys of the same type.</p>
