---
title: "Load_path(3)"
name: "load_path"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_path/"
description: "Load_path – Management of include directories."
---

<p>Load_path – Management of include directories.</p> <h2>Module</h2>
<p>Module Load_path</p> <h2>Documentation</h2>
<p>Module <b>Load_path</b> <br/> : <b>sig end</b></p>

<p>Management of include directories.</p>
<p>This module offers a high level interface to locating files in the load path, which is constructed from <b>-I</b> and <b>-H</b> command line flags and a few other parameters.</p>
<p>It makes the assumption that the contents of include directories doesn't change during the execution of the compiler.</p>

<p><i>val add_dir</i> : <b>hidden:bool -&gt; string -&gt; unit</b></p>
<p>Add a directory to the end of the load path (i.e. at lowest priority.)</p>

<p><i>val remove_dir</i> : <b>string -&gt; unit</b></p>
<p>Remove a directory from the load path</p>

<p><i>val reset</i> : <b>unit -&gt; unit</b></p>
<p>Remove all directories</p>

<p><i>module Dir :</i> <b>sig end</b></p>

<p><i>type auto_include_callback</i> = <b>(Dir.t -&gt; string -&gt; string option) -&gt; string -&gt; string</b></p>

<p>The type of callback functions on for <b>init ~auto_include</b></p>

<p><i>val no_auto_include</i> : <b>auto_include_callback</b></p>
<p>No automatic directory inclusion: misses in the load path raise <b>Not_found</b> as normal.</p>

<p><i>val init</i> : <b>auto_include:auto_include_callback -&gt;</b> <b>visible:string list -&gt; hidden:string list -&gt; unit</b></p>

<p><b>init ~visible ~hidden</b> is the same as <b>reset ();</b> <br/> List.iter add_dir (List.rev hidden); <br/> List.iter add_dir (List.rev visible)</p>

<p><i>val auto_include_otherlibs</i> : <b>(string -&gt; unit) -&gt; auto_include_callback</b></p>

<p><b>auto_include_otherlibs alert</b> is a callback function to be passed to <b>Load_path.init</b> and automatically adds <b>-I +lib</b> to the load path after calling <b>alert lib</b> .</p>

<p><i>val get_path_list</i> : <b>unit -&gt; string list</b></p>
<p>Return the list of directories passed to <b>add_dir</b> so far.</p>

<p><i>type paths</i> = { <br/> visible : <b>string list</b> ; <br/> hidden : <b>string list</b> ; <br/> }</p>

<p><i>val get_paths</i> : <b>unit -&gt; paths</b></p>
<p>Return the directories passed to <b>add_dir</b> so far.</p>

<p><i>val find</i> : <b>string -&gt; string</b></p>
<p>Locate a file in the load path. Raise <b>Not_found</b> if the file cannot be found. This function is optimized for the case where the filename is a basename, i.e. doesn't contain a directory separator.</p>

<p><i>val find_normalized</i> : <b>string -&gt; string</b></p>
<p>Same as <b>find</b> , but search also for normalized unit name (see <b>Misc.normalized_unit_filename</b> ), i.e. if name is <b>Foo.ml</b> , allow <b>/path/Foo.ml</b> and <b>/path/foo.ml</b> to match.</p>

<p><i>type visibility</i> = <br/> | Visible <br/> | Hidden</p>

<p><i>val find_normalized_with_visibility</i> : <b>string -&gt; string * visibility</b></p>
<p>Same as <b>find_normalized</b> , but also reports whether the cmi was found in a -I directory (Visible) or a -H directory (Hidden)</p>

<p><i>val add</i> : <b>Dir.t -&gt; unit</b></p>
<p><b>Deprecated.</b></p>

<p>Old name for <b>Load_path.append_dir</b></p>

<p><i>val append_dir</i> : <b>Dir.t -&gt; unit</b></p>

<p><b>append_dir d</b> adds <b>d</b> to the end of the load path (i.e. at lowest priority.</p>

<p><i>val prepend_dir</i> : <b>Dir.t -&gt; unit</b></p>

<p><b>prepend_dir d</b> adds <b>d</b> to the start of the load path (i.e. at highest priority.</p>

<p><i>val get_visible</i> : <b>unit -&gt; Dir.t list</b></p>
<p>Same as <b>get_paths ()</b> , except that it returns a <b>Dir.t list</b> , and doesn't include the -H paths.</p>
