---
title: "Consistbl.Make(3)"
name: "consistbl-make"
section: "3"
letter: "c"
url: "/docs/linux/man/3-consistbl-make/"
description: "Consistbl.Make – no description"
---

<p>Consistbl.Make – no description</p> <h2>Module</h2>
<p>Module Consistbl.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(Module_name : sig end) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;Module_name&quot;</p>
<p><b>sig end</b></p>

<p><i>type t</i></p>

<p><i>val create</i> : <b>unit -&gt; t</b></p>

<p><i>val clear</i> : <b>t -&gt; unit</b></p>

<p><i>val check</i> : <b>t -&gt; Module_name.t -&gt; Digest.t -&gt; Misc.filepath -&gt; unit</b></p>

<p><i>val check_noadd</i> : <b>t -&gt; Module_name.t -&gt; Digest.t -&gt; Misc.filepath -&gt; unit</b></p>

<p><i>val source</i> : <b>t -&gt; Module_name.t -&gt; Misc.filepath</b></p>

<p><i>val extract</i> : <b>Module_name.t list -&gt;</b> <b>t -&gt; (Module_name.t * Digest.t option) list</b></p>

<p><i>val extract_map</i> : <b>Module_name.Set.t -&gt;</b> <b>t -&gt; Digest.t option Module_name.Map.t</b></p>

<p><i>val filter</i> : <b>(Module_name.t -&gt; bool) -&gt; t -&gt; unit</b></p>

<p><i>exception Inconsistency</i> <b>of {</b> <br/> unit_name : <b>Module_name.t</b> ; <br/> inconsistent_source : <b>string</b> ; <br/> original_source : <b>string</b> ; <br/> }</p>

<p><i>exception Not_available</i> <b>of</b> <b>Module_name.t</b></p>
