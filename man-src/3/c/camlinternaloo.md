---
title: "CamlinternalOO(3)"
name: "camlinternaloo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternaloo/"
description: "CamlinternalOO – Run-time support for objects and classes."
---

<p>CamlinternalOO – Run-time support for objects and classes.</p> <h2>Module</h2>
<p>Module CamlinternalOO</p> <h2>Documentation</h2>
<p>Module <b>CamlinternalOO</b> <br/> : <b>sig end</b></p>

<p>Run-time support for objects and classes. All functions in this module are for system use only, not for the casual user.</p>

 <h3>Classes</h3>
<p><i>type tag</i></p>

<p><i>type label</i></p>

<p><i>type table</i></p>

<p><i>type meth</i></p>

<p><i>type t</i></p>

<p><i>type obj</i></p>

<p><i>type closure</i></p>

<p><i>val public_method_label</i> : <b>string -&gt; tag</b></p>

<p><i>val new_method</i> : <b>table -&gt; label</b></p>

<p><i>val new_variable</i> : <b>table -&gt; string -&gt; int</b></p>

<p><i>val new_methods_variables</i> : <b>table -&gt;</b> <b>string array -&gt; string array -&gt; label array</b></p>

<p><i>val get_variable</i> : <b>table -&gt; string -&gt; int</b></p>

<p><i>val get_variables</i> : <b>table -&gt; string array -&gt; int array</b></p>

<p><i>val get_method_label</i> : <b>table -&gt; string -&gt; label</b></p>

<p><i>val get_method_labels</i> : <b>table -&gt; string array -&gt; label array</b></p>

<p><i>val get_method</i> : <b>table -&gt; label -&gt; meth</b></p>

<p><i>val set_method</i> : <b>table -&gt; label -&gt; meth -&gt; unit</b></p>

<p><i>val set_methods</i> : <b>table -&gt; label array -&gt; unit</b></p>

<p><i>val narrow</i> : <b>table -&gt; string array -&gt; string array -&gt; string array -&gt; unit</b></p>

<p><i>val widen</i> : <b>table -&gt; unit</b></p>

<p><i>val add_initializer</i> : <b>table -&gt; (obj -&gt; unit) -&gt; unit</b></p>

<p><i>val dummy_table</i> : <b>table</b></p>

<p><i>val create_table</i> : <b>string array -&gt; table</b></p>

<p><i>val init_class</i> : <b>table -&gt; unit</b></p>

<p><i>val inherits</i> : <b>table -&gt;</b> <b>string array -&gt;</b> <b>string array -&gt;</b> <b>string array -&gt;</b> <b>t *</b> <b>(table -&gt; obj -&gt; Obj.t) *</b> <b>obj -&gt; bool -&gt; Obj.t array</b></p>

<p><i>val make_class</i> : <b>string array -&gt;</b> <b>(table -&gt; Obj.t -&gt; t) -&gt;</b> <b>t *</b> <b>(table -&gt; Obj.t -&gt; t) * Obj.t</b></p>

<p><i>type init_table</i></p>

<p><i>val make_class_store</i> : <b>string array -&gt;</b> <b>(table -&gt; t) -&gt;</b> <b>init_table -&gt; unit</b></p>

<p><i>val dummy_class</i> : <b>string * int * int -&gt;</b> <b>t *</b> <b>(table -&gt; Obj.t -&gt; t) * Obj.t</b></p>

 <h3>Objects</h3>
<p><i>val copy</i> : <b>(&lt; .. &gt; as 'a) -&gt; 'a</b></p>

<p><i>val create_object</i> : <b>table -&gt; obj</b></p>

<p><i>val create_object_opt</i> : <b>obj -&gt; table -&gt; obj</b></p>

<p><i>val run_initializers</i> : <b>obj -&gt; table -&gt; unit</b></p>

<p><i>val run_initializers_opt</i> : <b>obj -&gt;</b> <b>obj -&gt; table -&gt; obj</b></p>

<p><i>val create_object_and_run_initializers</i> : <b>obj -&gt; table -&gt; obj</b></p>

<p><i>val send</i> : <b>obj -&gt; tag -&gt; t</b></p>

<p><i>val sendcache</i> : <b>obj -&gt;</b> <b>tag -&gt; t -&gt; int -&gt; t</b></p>

<p><i>val sendself</i> : <b>obj -&gt; label -&gt; t</b></p>

<p><i>val get_public_method</i> : <b>obj -&gt; tag -&gt; closure</b></p>

 <h3>Table cache</h3>
<p><i>type tables</i></p>

<p><i>val lookup_tables</i> : <b>tables -&gt;</b> <b>closure array -&gt; tables</b></p>

 <h3>Builtins to reduce code size</h3>
<p><i>type impl</i> = <br/> | GetConst <br/> | GetVar <br/> | GetEnv <br/> | GetMeth <br/> | SetVar <br/> | AppConst <br/> | AppVar <br/> | AppEnv <br/> | AppMeth <br/> | AppConstConst <br/> | AppConstVar <br/> | AppConstEnv <br/> | AppConstMeth <br/> | AppVarConst <br/> | AppEnvConst <br/> | AppMethConst <br/> | MethAppConst <br/> | MethAppVar <br/> | MethAppEnv <br/> | MethAppMeth <br/> | SendConst <br/> | SendVar <br/> | SendEnv <br/> | SendMeth <br/> | Closure <b>of</b> <b>closure</b></p>

 <h3>Parameters</h3>
<p><i>type params</i> = {</p>
<p><b>mutable</b> compact_table : <b>bool</b> ;</p>
<p><b>mutable</b> copy_parent : <b>bool</b> ;</p>
<p><b>mutable</b> clean_when_copying : <b>bool</b> ;</p>
<p><b>mutable</b> retry_count : <b>int</b> ;</p>
<p><b>mutable</b> bucket_small_size : <b>int</b> ; <br/> }</p>

<p><i>val params</i> : <b>params</b></p>

 <h3>Statistics</h3>
<p><i>type stats</i> = { <br/> classes : <b>int</b> ; <br/> methods : <b>int</b> ; <br/> inst_vars : <b>int</b> ; <br/> }</p>

<p><i>val stats</i> : <b>unit -&gt; stats</b></p>
