---
title: "Asttypes(3)"
name: "asttypes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asttypes/"
description: "Asttypes – Auxiliary AST types used by parsetree and typedtree."
---

<p>Asttypes – Auxiliary AST types used by parsetree and typedtree.</p> <h2>Module</h2>
<p>Module Asttypes</p> <h2>Documentation</h2>
<p>Module <b>Asttypes</b> <br/> : <b>sig end</b></p>

<p>Auxiliary AST types used by parsetree and typedtree.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type constant</i> = <br/> | Const_int <b>of</b> <b>int</b> <br/> | Const_char <b>of</b> <b>char</b> <br/> | Const_string <b>of</b> <b>string * Location.t * string option</b> <br/> | Const_float <b>of</b> <b>string</b> <br/> | Const_int32 <b>of</b> <b>int32</b> <br/> | Const_int64 <b>of</b> <b>int64</b> <br/> | Const_nativeint <b>of</b> <b>nativeint</b></p>

<p><i>type rec_flag</i> = <br/> | Nonrecursive <br/> | Recursive</p>

<p><i>type direction_flag</i> = <br/> | Upto <br/> | Downto</p>

<p><i>type private_flag</i> = <br/> | Private <br/> | Public</p>

<p><i>type mutable_flag</i> = <br/> | Immutable <br/> | Mutable</p>

<p><i>type atomic_flag</i> = <br/> | Nonatomic <br/> | Atomic</p>

<p><i>type virtual_flag</i> = <br/> | Virtual <br/> | Concrete</p>

<p><i>type override_flag</i> = <br/> | Override <br/> | Fresh</p>

<p><i>type closed_flag</i> = <br/> | Closed <br/> | Open</p>

<p><i>type label</i> = <b>string</b></p>

<p><i>type arg_label</i> = <br/> | Nolabel <br/> | Labelled <b>of</b> <b>string</b> <i> </i> <br/> (* <b>label:T -&gt; ...</b></p>
<p> <br/> *) <br/> | Optional <b>of</b> <b>string</b> <i> </i> <br/> (* <b>?label:T -&gt; ...</b></p>
<p> <br/> *)</p>

<p><i>type</i> <b>'a</b> <i>loc</i> = <b>'a Location.loc</b> = { <br/> txt : <b>'a</b> ; <br/> loc : <b>Location.t</b> ; <br/> }</p>

<p><i>type variance</i> = <br/> | Covariant <br/> | Contravariant <br/> | NoVariance <br/> | Bivariant</p>

<p><i>type injectivity</i> = <br/> | Injective <br/> | NoInjectivity</p>

<p><i>val string_of_label</i> : <b>arg_label -&gt; string</b></p>
