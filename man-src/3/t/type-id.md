---
title: "Type.Id(3)"
name: "type-id"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-id/"
description: "Type.Id – Type identifiers."
---

<p>Type.Id – Type identifiers.</p> <h2>Module</h2>
<p>Module Type.Id</p> <h2>Documentation</h2>
<p>Module <b>Id</b> <br/> : <b>sig end</b></p>

<p>Type identifiers.</p>
<p>A type identifier is a value that denotes a type. Given two type identifiers, they can be tested for <b>Type.Id.provably_equal</b> to prove they denote the same type. Note that:</p>

<p>-Unequal identifiers do not imply unequal types: a given type can be denoted by more than one identifier.</p>
<p>-Type identifiers can be marshalled, but they get a new, distinct, identity on unmarshalling, so the equalities are lost.</p>
<p>See an <b>Type.Id.example</b> of use.</p>

 <h3>Type identifiers</h3>
<p><i>type</i> <b>!'a</b> <i>t</i></p>

<p>The type for identifiers for type <b>'a</b> .</p>

<p><i>val make</i> : <b>unit -&gt; 'a t</b></p>

<p><b>make ()</b> is a new type identifier.</p>

<p><i>val uid</i> : <b>'a t -&gt; int</b></p>

<p><b>uid id</b> is a runtime unique identifier for <b>id</b> .</p>

<p><i>val provably_equal</i> : <b>'a t -&gt; 'b t -&gt; ('a, 'b) Type.eq option</b></p>

<p><b>provably_equal i0 i1</b> is <b>Some Equal</b> if identifier <b>i0</b> is equal to <b>i1</b> and <b>None</b> otherwise.</p>

 <h3>Example</h3>
<p>The following shows how type identifiers can be used to implement a simple heterogeneous key-value dictionary. In contrast to <b>Map</b> values whose keys map to a single, homogeneous type of values, this dictionary can associate a different type of value to each key.</p>
<pre>(** Heterogeneous dictionaries. *)
module Dict : sig
  type t
  (** The type for dictionaries. *)

  type 'a key
  (** The type for keys binding values of type ['a]. *)

  val key : unit -&gt; 'a key
  (** [key ()] is a new dictionary key. *)

  val empty : t
  (** [empty] is the empty dictionary. *)

  val add : 'a key -&gt; 'a -&gt; t -&gt; t
  (** [add k v d] is [d] with [k] bound to [v]. *)

  val remove : 'a key -&gt; t -&gt; t
  (** [remove k d] is [d] with the last binding of [k] removed. *)

  val find : 'a key -&gt; t -&gt; 'a option
  (** [find k d] is the binding of [k] in [d], if any. *)
end = struct
  type 'a key = 'a Type.Id.t
  type binding = B : 'a key * 'a -&gt; binding
  type t = (int * binding) list

  let key () = Type.Id.make ()
  let empty = []
  let add k v d = (Type.Id.uid k, B (k, v)) :: d
  let remove k d = List.remove_assoc (Type.Id.uid k) d
  let find : type a. a key -&gt; t -&gt; a option = fun k d -&gt;
    match List.assoc_opt (Type.Id.uid k) d with
    | None -&gt; None
    | Some (B (k', v)) -&gt;
        match Type.Id.provably_equal k k' with
        | Some Type.Equal -&gt; Some v
        | None -&gt; assert false
end
</pre>
