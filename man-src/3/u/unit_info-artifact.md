---
title: "Unit_info.Artifact(3)"
name: "unit_info-artifact"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unit_info-artifact/"
description: "Unit_info.Artifact – Build artifacts"
---

<p>Unit_info.Artifact – Build artifacts</p> <h2>Module</h2>
<p>Module Unit_info.Artifact</p> <h2>Documentation</h2>
<p>Module <b>Artifact</b> <br/> : <b>sig end</b></p>

 <h3>Build artifacts</h3>

<p><i>type t</i></p>

<p>Metadata for a single compilation artifact:</p>
<p>-the module name associated to the artifact</p>
<p>-the filesystem path</p>
<p>-the input source file if it exists</p>

<p><i>val source_file</i> : <b>t -&gt; Unit_info.filename option</b></p>

<p><b>source_file a</b> is the source file of <b>a</b> if it exists.</p>

<p><i>val prefix</i> : <b>t -&gt; Unit_info.file_prefix</b></p>

<p><b>prefix a</b> is the filename prefix of the compilation artifact.</p>

<p><i>val filename</i> : <b>t -&gt; Unit_info.filename</b></p>

<p><b>filename u</b> is the filesystem path for a compilation artifact.</p>

<p><i>val modname</i> : <b>t -&gt; Unit_info.modname</b></p>

<p><b>modname a</b> is the module name of the compilation artifact.</p>

<p><i>val from_filename</i> : <b>Unit_info.filename -&gt; t</b></p>

<p><b>from_filename filename</b> reconstructs the module name <b>lax_modname_from_source filename</b> associated to the artifact <b>filename</b> .</p>
