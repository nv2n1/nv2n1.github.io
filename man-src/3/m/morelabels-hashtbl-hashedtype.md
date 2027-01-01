---
title: "MoreLabels.Hashtbl.HashedType(3)"
name: "morelabels-hashtbl-hashedtype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-hashtbl-hashedtype/"
description: "MoreLabels.Hashtbl.HashedType – The input signature of the functor MoreLabels.Hashtbl.Make."
---

<p>MoreLabels.Hashtbl.HashedType – The input signature of the functor MoreLabels.Hashtbl.Make.</p> <h2>Module type</h2>
<p>Module type MoreLabels.Hashtbl.HashedType</p> <h2>Documentation</h2>
<p>Module type <b>HashedType</b> <br/> = <b>sig end</b></p>

<p>The input signature of the functor <b>MoreLabels.Hashtbl.Make</b> .</p>

<p><i>type t</i></p>

<p>The type of the hashtable keys.</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equality predicate used to compare keys.</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>A hashing function on keys. It must be such that if two keys are equal according to <b>equal</b> , then they have identical hash values as computed by <b>hash</b> . Examples: suitable ( <b>equal</b> , <b>hash</b> ) pairs for arbitrary key types include</p>
<p>- ( <b>(=)</b> , <b>MoreLabels.Hashtbl.HashedType.hash</b> ) for comparing objects by structure (provided objects do not contain floats)</p>
<p>- ( <b>(fun x y -&gt; compare x y = 0)</b> , <b>MoreLabels.Hashtbl.HashedType.hash</b> ) for comparing objects by structure and handling <b>nan</b> correctly</p>
<p>- ( <b>(==)</b> , <b>MoreLabels.Hashtbl.HashedType.hash</b> ) for comparing objects by physical equality (e.g. for mutable or cyclic objects).</p>
