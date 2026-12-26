---

title: "ocamldep(1)"
name: "ocamldep"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamldep/"
description: "ocamldep – Dependency generator for OCaml"
---

<p>ocamldep – Dependency generator for OCaml</p>
 <h2>SYNOPSIS</h2>
<pre><code>ocamldep [ options ] filename ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1) command scans a set of OCaml source files (.ml and .mli files) for references to external compilation units, and outputs dependency lines in a format suitable for the <b><a href="/docs/linux/man/1-make/">make</a></b>(1) utility. This ensures that make will compile the source files in the correct order, and recompile those files that need to when a source file is modified.</p>
<p>The typical usage is:</p>
<p>ocamldep <i>options</i> *.mli *.ml &gt; .depend</p>
<p>where .depend is the file that should contain the dependencies.</p>
<p>Dependencies are generated both for compiling with the bytecode compiler <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) and with the native-code compiler <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1).</p>
 <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1).</p>
<dl> 
<dt><b>-absname</b></dt> 
<dd>Show absolute filenames in error messages.</dd> 
<dt><b>-no-absname</b></dt> 
<dd>Do not try to show absolute filenames in error messages (default).</dd> 
<dt><b>-all</b></dt> 
<dd>Generate dependencies on all required files, rather than assuming implicit dependencies.</dd> 
<dt><b>-allow-approx</b></dt> 
<dd>Allow falling back on a lexer-based approximation when parsing fails.</dd> 
<dt><b>-as-map</b></dt> 
<dd>For the following files, do not include delayed dependencies for module aliases. This option assumes that they are compiled using options &quot;-no-alias-deps -w -49&quot;, and that those files or their interface are passed with the &quot;-map&quot; option when computing dependencies for other files. Note also that for dependencies to be correct in the implementation of a map file, its interface should not coerce any of the aliases it contains.</dd> 
<dt><b>-debug-map</b></dt> 
<dd>Dump the delayed dependency map for each map file.</dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add the given directory to the list of directories searched for source files. If a source file foo.ml mentions an external compilation unit Bar, a dependency on that unit's interface bar.cmi is generated only if the source for bar is found in the current directory or in one of the directories specified with <b>-I</b>. Otherwise, Bar is assumed to be a module from the standard library, and no dependencies are generated. For programs that span multiple directories, it is recommended to pass <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1) the same <b>-I</b> options that are passed to the compiler.</dd> 
<dt><b>-nocwd</b></dt> 
<dd>Do not add current working directory to the list of include directories.</dd> 
<dt><b>-impl</b><i> file</i></dt> 
<dd>Process <i>file</i> as a .ml file.</dd> 
<dt><b>-intf</b><i> file</i></dt> 
<dd>Process <i>file</i> as a .mli file.</dd> 
<dt><b>-keywords</b><i> version+list</i></dt> 
<dd>Set keywords according to the <i>version+list</i> specification.</dd> 
<dt><b>-map</b><i> file</i></dt> 
<dd>Read an propagate the delayed dependencies for module aliases in <i>file</i>, so that the following files will depend on the exported aliased modules if they use them.</dd> 
<dt><b>-ml-synonym</b><i> .ext</i></dt> 
<dd>Consider the given extension (with leading dot) to be a synonym for .ml.</dd> 
<dt><b>-mli-synonym</b><i> .ext</i></dt> 
<dd>Consider the given extension (with leading dot) to be a synonym for .mli.</dd> 
<dt><b>-modules</b></dt> 
<dd>Output raw dependencies of the form <i>filename</i>:<i> Module1 Module2</i> ... <i>ModuleN</i> where <i>Module1</i>, ...,<i> ModuleN</i> are the names of the compilation units referenced within the file <i>filename</i>, but these names are not resolved to source file names. Such raw dependencies cannot be used by <b><a href="/docs/linux/man/1-make/">make</a></b>(1), but can be post-processed by other tools such as <b>Omake</b>(1).</dd> 
<dt><b>-native</b></dt> 
<dd>Generate dependencies for a pure native-code program (no bytecode version). When an implementation file (.ml file) has no explicit interface file (.mli file), <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1) generates dependencies on the bytecode compiled file (.cmo file) to reflect interface changes. This can cause unnecessary bytecode recompilations for programs that are compiled to native-code only. The flag <b>-native</b> causes dependencies on native compiled files (.cmx) to be generated instead of on .cmo files. (This flag makes no difference if all source files have explicit .mli interface files.)</dd> 
<dt><b>-one-line</b></dt> 
<dd>Output one line per file, regardless of the length.</dd> 
<dt><b>-open</b><i> module</i></dt> 
<dd>Assume that module <i>module</i> is opened before parsing each of the following files.</dd> 
<dt><b>-pp</b><i> command</i></dt> 
<dd>Cause <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1) to call the given <i>command</i> as a preprocessor for each source file.</dd> 
<dt><b>-ppx</b><i> command</i></dt> 
<dd>Pipe abstract syntax tree through preprocessor <i>command</i>.</dd> 
<dt><b>-shared</b></dt> 
<dd>Generate dependencies for native plugin files (.cmxs) in addition to native compiled files (.cmx).</dd> 
<dt><b>-slash</b></dt> 
<dd>(Windows) Use forward slash / instead of backslash \ in file paths. Under Unix, this option does nothing.</dd> 
<dt><b>-no-slash</b></dt> 
<dd>(Windows) Preserve any backslash \ in file paths. Under Unix, this option does nothing.</dd> 
<dt><b>-sort</b></dt> 
<dd>Sort files according to their dependencies.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version string and exit.</dd> 
<dt><b>-vnum</b></dt> 
<dd>Print short version number and exit.</dd> 
<dt><b>-args</b><i> file</i></dt> 
<dd>Read additional newline separated command line arguments from <i>file</i>.</dd> 
<dt><b>-args0</b><i> file</i></dt> 
<dd>Read additional NUL separated command line arguments from <i>file</i>.</dd> 
<dt><b>-help</b> or <b>--help</b></dt> 
<dd>Display a short usage summary and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1), <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;Dependency generator&quot;.</p>
