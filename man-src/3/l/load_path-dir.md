---
title: "Load_path.Dir(3)"
name: "load_path-dir"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_path-dir/"
description: "Load_path.Dir – no description"
---

<p>Load_path.Dir – no description</p> <h2>Module</h2>
<p>Module Load_path.Dir</p> <h2>Documentation</h2>
<p>Module <b>Dir</b> <br/> : <b>sig end</b></p>

<p><i>type t</i></p>

<p>Represent one directory in the load path.</p>

<p><i>val create</i> : <b>hidden:bool -&gt; string -&gt; t</b></p>

<p><i>val path</i> : <b>t -&gt; string</b></p>

<p><i>val files</i> : <b>t -&gt; string list</b></p>
<p>All the files in that directory. This doesn't include files in sub-directories of this directory.</p>

<p><i>val hidden</i> : <b>t -&gt; bool</b></p>
<p>If the modules in this directory should not be bound in the initial scope</p>

<p><i>val find</i> : <b>t -&gt; string -&gt; string option</b></p>

<p><b>find dir fn</b> returns the full path to <b>fn</b> in <b>dir</b> .</p>

<p><i>val find_normalized</i> : <b>t -&gt; string -&gt; string option</b></p>
<p>As <b>Load_path.Dir.find</b> , but search also for uncapitalized name, i.e. if name is Foo.ml, either /path/Foo.ml or /path/foo.ml may be returned.</p>
