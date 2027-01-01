---
title: "Unit_info(3)"
name: "unit_info"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unit_info/"
description: "Unit_info – This module centralize the handling of compilation files and their metadata."
---

<p>Unit_info – This module centralize the handling of compilation files and their metadata.</p> <h2>Module</h2>
<p>Module Unit_info</p> <h2>Documentation</h2>
<p>Module <b>Unit_info</b> <br/> : <b>sig end</b></p>

<p>This module centralize the handling of compilation files and their metadata.</p>
<p>Maybe more importantly, this module provides functions for deriving module names from strings or filenames.</p>

 <h3>Module name convention and computation</h3>
<p><i>type intf_or_impl</i> = <br/> | Intf <br/> | Impl</p>

<p><i>type modname</i> = <b>string</b></p>

<p><i>type filename</i> = <b>string</b></p>

<p><i>type file_prefix</i> = <b>string</b></p>

<p><i>type error</i> = <br/> | Invalid_encoding <b>of</b> <b>filename</b></p>

<p><i>exception Error</i> <b>of</b> <b>error</b></p>

<p><i>val modulize</i> : <b>string -&gt; modname</b></p>

<p><b>modulize s</b> capitalizes the first letter of <b>s</b> .</p>

<p><i>val normalize</i> : <b>string -&gt; string</b></p>

<p><b>normalize s</b> uncapitalizes the first letter of <b>s</b> .</p>

<p><i>val lax_modname_from_source</i> : <b>filename -&gt; modname</b></p>

<p><b>lax_modname_from_source filename</b> is <b>modulize stem</b> where <b>stem</b> is the basename of the filename <b>filename</b> stripped from all its extensions. For instance, <b>lax_modname_from_source &quot;/pa.th/x.ml.pp&quot;</b> is <b>&quot;X&quot;</b> .</p>

<p><i>val strict_modname_from_source</i> : <b>filename -&gt; modname</b></p>
<p>Same as <b>Unit_info.lax_modname_from_source</b> but raises an <b>Unit_info.error.Invalid_encoding</b> error on filename with invalid utf8 encoding.</p>

 <h3>Module name validation function</h3>
<p><i>val is_unit_name</i> : <b>modname -&gt; bool</b></p>

<p><b>is_unit_name name</b> is true only if <b>name</b> can be used as a valid module name.</p>

 <h3>Metadata for compilation unit</h3>
<p><i>type t</i></p>

<p>Metadata for a compilation unit:</p>
<p>-the module name associated to the unit</p>
<p>-the filename prefix (dirname + basename with all extensions stripped) for compilation artifacts</p>
<p>-the input source file For instance, when calling <b>ocamlopt dir/x.mli -o target/y.cmi</b> ,</p>
<p>-the input source file is <b>dir/x.mli</b></p>

<p>-the module name is <b>Y</b></p>

<p>-the prefix is <b>target/y</b></p>

<p><i>val source_file</i> : <b>t -&gt; filename</b></p>

<p><b>source_file u</b> is the source file of <b>u</b> .</p>

<p><i>val prefix</i> : <b>t -&gt; file_prefix</b></p>

<p><b>prefix u</b> is the filename prefix of the unit.</p>

<p><i>val modname</i> : <b>t -&gt; modname</b></p>

<p><b>modname u</b> or <b>artifact_modname a</b> is the module name of the unit or compilation artifact.</p>

<p><i>val kind</i> : <b>t -&gt; intf_or_impl</b></p>

<p><b>kind u</b> is the kind (interface or implementation) of the unit.</p>

<p><i>val check_unit_name</i> : <b>t -&gt; unit</b></p>

<p><b>check_unit_name u</b> prints a warning if the derived module name <b>modname u</b> should not be used as a module name as specified by <b>Unit_info.is_unit_name</b> <b>~strict:true</b> .</p>

<p><i>val make</i> : <b>?check_modname:bool -&gt;</b> <b>source_file:filename -&gt;</b> <b>intf_or_impl -&gt; file_prefix -&gt; t</b></p>

<p><b>make ~check ~source_file kind prefix</b> associates both the <b>source_file</b> and the module name <b>Unit_info.lax_modname_from_source</b> <b>target_prefix</b> to the prefix filesystem path <b>prefix</b> .</p>
<p>If <b>check_modname=true</b> , this function emits a warning if the derived module name is not valid according to <b>Unit_info.check_unit_name</b> .</p>

<p><i>module Artifact :</i> <b>sig end</b></p>

 <h3>Build artifacts</h3>
 <h3>Derived build artifact metadata</h3>
<p><i>val cmi</i> : <b>t -&gt; Artifact.t</b></p>
<p>Those functions derive a specific <b>artifact</b> metadata from an <b>unit</b> metadata.</p>

<p><i>val cmo</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val cmx</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val obj</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val cmt</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val cmti</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val annot</i> : <b>t -&gt; Artifact.t</b></p>

<p><i>val companion_obj</i> : <b>Artifact.t -&gt; Artifact.t</b></p>
<p>The functions below change the type of an artifact by updating the extension of its filename. Those functions purposefully do not cover all artifact kinds because we want to track which artifacts are assumed to be bundled together.</p>

<p><i>val companion_cmt</i> : <b>Artifact.t -&gt; Artifact.t</b></p>

<p><i>val companion_cmi</i> : <b>Artifact.t -&gt; Artifact.t</b></p>
<p>Beware that <b>companion_cmi a</b> strips all extensions from the filename of <b>a</b> before adding the <b>&quot;.cmi&quot;</b> suffix contrarily to the other functions which only remove the rightmost extension. In other words, the companion cmi of a file <b>something.d.cmo</b> is <b>something.cmi</b> and not <b>something.d.cmi</b> .</p>

 <h3>Mli and cmi derived from implementation files</h3>
<p>The compilation of module implementation changes in presence of mli and cmi files, the function belows help to handle this.</p>
<p><i>val mli_from_source</i> : <b>t -&gt; filename</b></p>

<p><b>mli_from_source u</b> is the interface source filename associated to the unit <b>u</b> . The actual suffix depends on <b>Config.interface_suffix</b> .</p>

<p><i>val mli_from_artifact</i> : <b>Artifact.t -&gt; filename</b></p>

<p><b>mli_from_artifact t</b> is the name of the interface source file derived from the artifact <b>t</b> . This variant is necessary when handling artifacts derived from an unknown source files (e.g. packed modules).</p>

<p><i>val is_cmi</i> : <b>Artifact.t -&gt; bool</b></p>
<p>Check if the artifact is a cmi</p>

<p><i>val find_normalized_cmi</i> : <b>t -&gt; Artifact.t</b></p>

<p><b>find_normalized_cmi u</b> finds in the load_path a file matching the module name <b>modname u</b> .</p>

<p><b>Raises Not_found</b> if no such cmi exists</p>
