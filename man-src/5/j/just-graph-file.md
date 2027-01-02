---
title: "just-graph-file(5)"
name: "just-graph-file"
section: "5"
letter: "j"
url: "/docs/linux/man/5-just-graph-file/"
description: "just-graph-file – The format of the action graph used by justbuild(1)"
---

<p>just-graph-file – The format of the action graph used by <b></b><b>justbuild</b><b></b>(1)</p> <h2>DESCRIPTION</h2>
<p>The file is read as JSON. Any other serialization describing the same JSON object is equivalent. We assume, that in JSON objects, each key occurs at most once; it is implementation defined how repetitions of the same key are treated.</p> <h3>Artifacts and their serialization</h3>
<p>There are five different kind of artifacts. The serialization of the artifact is always a JSON object with two keys: <i></i><i>&quot;type&quot;</i><i></i> and <i></i><i>&quot;data&quot;</i><i></i>. The value for <i></i><i>&quot;type&quot;</i><i></i> is always on of the strings <i></i><i>&quot;LOCAL&quot;</i><i></i>, <i></i><i>&quot;KNOWN&quot;</i><i></i>, <i></i><i>&quot;ACTION&quot;</i><i></i>, <i></i><i>&quot;TREE&quot;</i><i></i>, or <i></i><i>&quot;TREE_OVERLAY&quot;</i><i></i>. The value for <i></i><i>&quot;data&quot;</i><i></i> is a JSON object with keys depending on which type the artifact is of.</p>
<dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;LOCAL&quot;</i><i></i> artifacts refer to source files in a logical repository. The describing data are</dd>
</dl> <ul> <li>the <i></i><i>&quot;repository&quot;</i><i></i>, given as its global name, and</li> <li>the <i></i><i>&quot;path&quot;</i><i></i>, given as path relative to the root of that repository.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;KNOWN&quot;</i><i></i> artifacts are described by the hash of their content. The describing data are</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the <i></i><i>&quot;file_type&quot;</i><i></i>, which is a one-letter string,</dd>
</dl> <ul> <li><i></i><i>&quot;f&quot;</i><i></i> for regular, non-executable files,</li> <li><i></i><i>&quot;x&quot;</i><i></i> for executable files, or</li> <li><i></i><i>&quot;t&quot;</i><i></i> for trees.</li>
</ul> <ul> <li>the <i></i><i>&quot;id&quot;</i><i></i> specifying the (applicable) hash of the file given as its hexadecimal encoding, a string, and</li> <li>the <i></i><i>&quot;size&quot;</i><i></i> of the artifact, a number, in bytes.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;ACTION&quot;</i><i></i> artifacts are the outputs of actions. The defining data are</dd>
</dl> <ul> <li>the <i></i><i>&quot;id&quot;</i><i></i>, a string with the name of the action, and</li> <li>the <i></i><i>&quot;path&quot;</i><i></i>, specifying the path of this output artifact, relative to the root of the action directory</li>
</ul> <dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;TREE&quot;</i><i></i> artifacts refer to trees defined in the action graph. The defining data are</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the <i></i><i>&quot;id&quot;</i><i></i>, a string with the name of the tree.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;TREE_OVERLAY&quot;</i><i></i> artifacts refer to trees defined as the result of overlaying earlier trees. The defining data are</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the <i></i><i>&quot;id&quot;</i><i></i>, a string with the name of the tree overlay.</dd>
</dl> <h3>Actions and their serialization</h3>
<p>Actions are given by the data described in the following sections. For each item a key is associated and the serialization of the action is a JSON object mapping those keys to the respective serialization of the values. For some data items default values are given; if the value for the respective item equals the default, the respective key-value pair may be omitted in the serialization.</p>
<ul> <li><i></i><i>&quot;command&quot;</i><i></i> specifies the command to be executed. It is a non-empty list of strings that forms the argument vector; the first entry is taken as program. This key is mandatory.</li> <li><i></i><i>&quot;env&quot;</i><i></i> specifies the environment variables the command should be executed with. It is given as map from strings to strings. The default is the empty map.</li> <li><i></i><i>&quot;input&quot;</i><i></i> describes the files available to the action. The action must not modify them in any way. They are specified as map from paths to artifacts (the latter serialized as described). Paths have to be relative paths and are taken relative to the working directory of the action. The default is the empty map.</li> <li><i></i><i>&quot;output&quot;</i><i></i> describes the files the action is supposed to generate, if any. It is given as a list of strings, each specifying a file name by a path relative to the working directory of the action. The default is the empty list. However, every action has to produce some form of output, so if <i></i><i>&quot;output&quot;</i><i></i> is empty, <i></i><i>&quot;output_dirs&quot;</i><i></i> cannot be empty.</li> <li><i></i><i>&quot;output_dirs&quot;</i><i></i> describes the directory output of the action, if any. It is given as a list of strings, each specifying the a directory name by a path relative to the working directory of the action. The <i></i><i>&quot;output_dirs&quot;</i><i></i> may also specify directories from which individual files are specified as <i></i><i>&quot;output&quot;</i><i></i>. The default value for <i></i><i>&quot;output_dirs&quot;</i><i></i> is the empty list. However, every action to produce some form of output, so if <i></i><i>&quot;output_dirs&quot;</i><i></i> is empty, <i></i><i>&quot;output&quot;</i><i></i> cannot be empty.</li> <li><i></i><i>&quot;may_fail&quot;</i><i></i> can either be <i></i><i>null</i><i></i> or a string. If it is a string, the build should be continued, even if that action returns a non-zero exit state. If the action returns a non-zero exit code, that string should be shown to the user in a suitable way (e.g., printing on the console). Otherwise (i.e., if no <i></i><i>&quot;may_fail&quot;</i><i></i> string is given), the build should be aborted if the action returns a non-zero exit code. The default for <i></i><i>&quot;may_fail&quot;</i><i></i> is <i></i><i>null</i><i></i>, i.e., abort on non-zero exit code.</li> <li><i></i><i>&quot;no_cache&quot;</i><i></i> is a boolean. If <i></i><i>true</i><i></i>, the action should never be cached, not even on success. The default is <i></i><i>false</i><i></i>.</li>
</ul> <h3>The graph format</h3>
<p>The action graph is given by a JSON object.</p>
<ul> <li>The value for the key <i></i><i>&quot;blobs&quot;</i><i></i> is a list of strings. Those strings should be considered known; they might (additionally to what was agreed ahead of time as known) referred to as <i></i><i>&quot;KNOWN&quot;</i><i></i> artifacts.</li> <li>The value for the key <i></i><i>&quot;trees&quot;</i><i></i> is a JSON object, mapping the names of trees to their definition. The definition of a tree is JSON object mapping paths to artifacts (serialized in the way described earlier). The paths are always interpreted as relative paths, relative to the root of the tree. It is not a requirement that a new tree is defined for every subdirectory; if a path contains the hierarchy separator, which is slash, then implicitly a subdirectory is present, and all path going through that subdirectory contribute to its content. It is, however, an error, if the a path is a prefix of another one (with the comparison done in the canonical form of that path).</li> <li>The value for the key <i></i><i>&quot;actions&quot;</i><i></i> is a JSON object, mapping names of actions to their respective definition (serialized as JSON).</li> <li>The optional value (with default {}) for the key <i></i><i>&quot;tree_overlays&quot;</i><i></i> is a JSON object mapping the names of tree overlay to their definition. The definition is a JSON object with the following keys.</li>
</ul> <ul> <li>For the key <i></i><i>&quot;trees&quot;</i><i></i> a JSON array of the artifacts to be overlayed in the order they are to be overlayed (with latest-wins semantics for each path).</li> <li>For the key <i></i><i>&quot;disjoint&quot;</i><i></i> a boolean indicating if it is to be considered an error of a conflict arises on any path of the trees to be overlayed.</li>
</ul> <h3>Additional keys</h3>
<p>Any JSON object described here might have additional keys on top of the ones described. Implementations reading the graph have to accept and ignore those. Implementations writing action-graph files should be aware that a future version of this file format might give a specific meaning to those extra keys.</p>
<p>Graphs written by <b></b><b>justbuild</b><b></b>(1) have the additional key <i></i><i>&quot;origins&quot;</i><i></i> in each action. The value is a list of all places where this action was requested (so often, but not always, the list has length 1). Each such place is described by a JSON object with the following keys.</p>
<ul> <li><i></i><i>&quot;target&quot;</i><i></i> The target in which the action was requested. It is given as a list, either a full qualified named target given as <i></i><i>&quot;@&quot;</i><i></i> followed by global repository name, module, and target name, or an anonymous target, given by <i></i><i>&quot;#&quot;</i><i></i> followed by a hash of the rule binding and the node name.</li> <li><i></i><i>&quot;subtask&quot;</i><i></i> The running number, starting from 0, of the action, as given by the (deterministic) evaluation order of he defining expression for the rule that defined the target.</li> <li><i></i><i>&quot;config&quot;</i><i></i> The effective configuration for that target, a JSON object.</li>
</ul> <h2>See also</h2>
<p><b></b><b>justbuild</b><b></b>(1)</p>
