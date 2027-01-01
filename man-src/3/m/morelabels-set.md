---
title: "MoreLabels.Set(3)"
name: "morelabels-set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-set/"
description: "MoreLabels.Set – no description"
---

<p>MoreLabels.Set – no description</p> <h2>Module</h2>
<p>Module MoreLabels.Set</p> <h2>Documentation</h2>
<p>Module <b>Set</b> <br/> : <b>sig end</b></p>

<p>Sets over ordered types.</p>
<p>This module implements the set data structure, given a total ordering function over the set elements. All operations over sets are purely applicative (no side-effects). The implementation uses balanced binary trees, and is therefore reasonably efficient: insertion and membership take time logarithmic in the size of the set, for instance.</p>
<p>The <b>MoreLabels.Set.Make</b> functor constructs implementations for any type, given a <b>compare</b> function. For instance:</p>
<pre>       module IntPairs =
         struct
           type t = int * int
           let compare (x0,y0) (x1,y1) =
             match Stdlib.compare x0 x1 with
                 0 -&gt; Stdlib.compare y0 y1
               | c -&gt; c
         end

       module PairsSet = Set.Make(IntPairs)

       let m = PairsSet.(empty |&gt; add (2,3) |&gt; add (5,7) |&gt; add (11,13))
     
</pre>
<p>This creates a new module <b>PairsSet</b> , with a new type <b>PairsSet.t</b> of sets of <b>int * int</b> .</p>
<p><i>module type OrderedType =</i> <b>sig end</b></p>

<p>Input signature of the functor <b>MoreLabels.Set.Make</b> .</p>

<p><i>module type S =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>MoreLabels.Set.Make</b> .</p>

<p><i>module Make :</i> <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the set structure given a totally ordered type.</p>
