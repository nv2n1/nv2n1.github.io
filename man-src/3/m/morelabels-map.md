---
title: "MoreLabels.Map(3)"
name: "morelabels-map"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-map/"
description: "MoreLabels.Map – no description"
---

<p>MoreLabels.Map – no description</p> <h2>Module</h2>
<p>Module MoreLabels.Map</p> <h2>Documentation</h2>
<p>Module <b>Map</b> <br/> : <b>sig end</b></p>

<p>Association tables over ordered types.</p>
<p>This module implements applicative association tables, also known as finite maps or dictionaries, given a total ordering function over the keys. All operations over maps are purely applicative (no side-effects). The implementation uses balanced binary trees, and therefore searching and insertion take time logarithmic in the size of the map.</p>
<p>For instance:</p>
<pre>       module IntPairs =
         struct
           type t = int * int
           let compare (x0,y0) (x1,y1) =
             match Stdlib.compare x0 x1 with
                 0 -&gt; Stdlib.compare y0 y1
               | c -&gt; c
         end

       module PairsMap = Map.Make(IntPairs)

       let m = PairsMap.(empty |&gt; add (0,1) &quot;hello&quot; |&gt; add (1,0) &quot;world&quot;)
     
</pre>
<p>This creates a new module <b>PairsMap</b> , with a new type <b>'a PairsMap.t</b> of maps from <b>int * int</b> to <b>'a</b> . In this example, <b>m</b> contains <b>string</b> values so its type is <b>string PairsMap.t</b> .</p>
<p><i>module type OrderedType =</i> <b>sig end</b></p>

<p>Input signature of the functor <b>MoreLabels.Map.Make</b> .</p>

<p><i>module type S =</i> <b>sig end</b></p>

<p>Output signature of the functor <b>MoreLabels.Map.Make</b> .</p>

<p><i>module Make :</i> <b>(Ord : OrderedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the map structure given a totally ordered type.</p>
