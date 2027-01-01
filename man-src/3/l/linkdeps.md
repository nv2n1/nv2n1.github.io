---
title: "Linkdeps(3)"
name: "linkdeps"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linkdeps/"
description: "Linkdeps – no description"
---

<p>Linkdeps – no description</p> <h2>Module</h2>
<p>Module Linkdeps</p> <h2>Documentation</h2>
<p>Module <b>Linkdeps</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>The state of the linking check. It keeps track of compilation units provided and required so far.</p>

<p><i>type compunit</i> = <b>string</b></p>

<p><i>type filename</i> = <b>string</b></p>

<p><i>val create</i> : <b>complete:bool -&gt; t</b></p>

<p><b>create ~complete</b> returns an empty state. If <b>complete</b> is <b>true</b> , missing compilation units will be treated as errors.</p>

<p><i>val add</i> : <b>t -&gt;</b> <b>filename:filename -&gt;</b> <b>compunit:compunit -&gt;</b> <b>provides:compunit list -&gt; requires:compunit list -&gt; unit</b></p>

<p><b>add t ~filename ~compunit ~provides ~requires</b> registers the compilation unit <b>compunit</b> found in <b>filename</b> to <b>t</b> .</p>
<p>- <b>provides</b> are units and sub-units provided by <b>compunit</b></p>

<p>- <b>requires</b> are units required by <b>compunit</b></p>

<p><b>add</b> should be called in reverse topological order.</p>

<p><i>val required</i> : <b>t -&gt; compunit -&gt; bool</b></p>

<p><b>required t compunit</b> returns <b>true</b> if <b>compunit</b> is a dependency of previously added compilation units.</p>

<p><i>type compunit_and_source</i> = { <br/> compunit : <b>compunit</b> ; <br/> filename : <b>filename</b> ; <br/> }</p>

<p><i>type error</i> = <br/> | Missing_implementations <b>of</b> <b>(compunit * compunit_and_source list) list</b> <br/> | Wrong_link_order <b>of</b> <b>(compunit_and_source * compunit_and_source list) list</b> <br/> | Multiple_definitions <b>of</b> <b>(compunit * filename list) list</b></p>

<p><i>val check</i> : <b>t -&gt; error option</b></p>

<p><b>check t</b> should be called once all the compilation units to be linked have been added. It returns some error if:</p>
<p>-There are some missing implementations and <b>complete</b> is <b>true</b></p>

<p>-Some implementation appear before their dependencies</p>

<p><i>val report_error</i> : <b>print_filename:string Format_doc.printer -&gt;</b> <b>error Format_doc.format_printer</b></p>

<p><i>val report_error_doc</i> : <b>print_filename:string Format_doc.printer -&gt; error Format_doc.printer</b></p>
