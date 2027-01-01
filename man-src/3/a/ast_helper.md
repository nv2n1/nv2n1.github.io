---
title: "Ast_helper(3)"
name: "ast_helper"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper/"
description: "Ast_helper – Helpers to produce Parsetree fragments"
---

<p>Ast_helper – Helpers to produce Parsetree fragments</p> <h2>Module</h2>
<p>Module Ast_helper</p> <h2>Documentation</h2>
<p>Module <b>Ast_helper</b> <br/> : <b>sig end</b></p>

<p>Helpers to produce Parsetree fragments</p>
<p>Warning This module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type</i> <b>'a</b> <i>with_loc</i> = <b>'a Location.loc</b></p>

<p><i>type loc</i> = <b>Location.t</b></p>

<p><i>type lid</i> = <b>Longident.t with_loc</b></p>

<p><i>type str</i> = <b>string with_loc</b></p>

<p><i>type str_opt</i> = <b>string option with_loc</b></p>

<p><i>type attrs</i> = <b>Parsetree.attribute list</b></p>

 <h3>Default locations</h3>
<p><i>val default_loc</i> : <b>loc ref</b></p>
<p>Default value for all optional location arguments.</p>

<p><i>val with_default_loc</i> : <b>loc -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>
<p>Set the <b>default_loc</b> within the scope of the execution of the provided function.</p>

 <h3>Constants</h3>
<p><i>module Const :</i> <b>sig end</b></p>

<p><i>module Attr :</i> <b>sig end</b></p>

 <h3>Attributes</h3>
 <h3>Core language</h3>
<p><i>module Typ :</i> <b>sig end</b></p>

<p>Type expressions</p>

<p><i>module Pat :</i> <b>sig end</b></p>

<p>Patterns</p>

<p><i>module Exp :</i> <b>sig end</b></p>

<p>Expressions</p>

<p><i>module Val :</i> <b>sig end</b></p>

<p>Value declarations</p>

<p><i>module Type :</i> <b>sig end</b></p>

<p>Type declarations</p>

<p><i>module Te :</i> <b>sig end</b></p>

<p>Type extensions</p>

 <h3>Module language</h3>
<p><i>module Mty :</i> <b>sig end</b></p>

<p>Module type expressions</p>

<p><i>module Mod :</i> <b>sig end</b></p>

<p>Module expressions</p>

<p><i>module Sig :</i> <b>sig end</b></p>

<p>Signature items</p>

<p><i>module Str :</i> <b>sig end</b></p>

<p>Structure items</p>

<p><i>module Md :</i> <b>sig end</b></p>

<p>Module declarations</p>

<p><i>module Ms :</i> <b>sig end</b></p>

<p>Module substitutions</p>

<p><i>module Mtd :</i> <b>sig end</b></p>

<p>Module type declarations</p>

<p><i>module Mb :</i> <b>sig end</b></p>

<p>Module bindings</p>

<p><i>module Opn :</i> <b>sig end</b></p>

<p>Opens</p>

<p><i>module Incl :</i> <b>sig end</b></p>

<p>Includes</p>

<p><i>module Vb :</i> <b>sig end</b></p>

<p>Value bindings</p>

 <h3>Class language</h3>
<p><i>module Cty :</i> <b>sig end</b></p>

<p>Class type expressions</p>

<p><i>module Ctf :</i> <b>sig end</b></p>

<p>Class type fields</p>

<p><i>module Cl :</i> <b>sig end</b></p>

<p>Class expressions</p>

<p><i>module Cf :</i> <b>sig end</b></p>

<p>Class fields</p>

<p><i>module Ci :</i> <b>sig end</b></p>

<p>Classes</p>

<p><i>module Csig :</i> <b>sig end</b></p>

<p>Class signatures</p>

<p><i>module Cstr :</i> <b>sig end</b></p>

<p>Class structures</p>

<p><i>module Rf :</i> <b>sig end</b></p>

<p>Row fields</p>

<p><i>module Of :</i> <b>sig end</b></p>

<p>Object fields</p>
