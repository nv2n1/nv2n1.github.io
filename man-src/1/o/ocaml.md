---

title: "ocaml(1)"
name: "ocaml"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocaml/"
description: "ocaml – The OCaml interactive toplevel"
---

<p>ocaml – The OCaml interactive toplevel</p>
 <h2>SYNOPSIS</h2>
<pre><code>ocaml [ options ] [ object-files ] [
    script-file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1) command is the toplevel system for OCaml, that permits interactive use of the OCaml system through a read-eval-print loop. In this mode, the system repeatedly reads OCaml phrases from standard input, then typechecks, compiles and evaluates them, then prints the inferred type and result value, if any. End-of-file on standard input terminates <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1).</p>
<p>Input to the toplevel can span several lines. It begins after the # (sharp) prompt printed by the system and is terminated by ;; (a double-semicolon) followed by optional white space and an end of line. The toplevel input consists in one or several toplevel phrases.</p>
<p>If one or more <i>object-files</i> (ending in .cmo or .cma) are given on the command line, they are loaded silently before starting the toplevel.</p>
<p>If a <i>script-file</i> is given, phrases are read silently from the file, errors printed on standard error. <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1) exits after the execution of the last phrase.</p>
 <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1).</p>
<dl> 
<dt><b>-absname</b></dt> 
<dd>Show absolute filenames in error messages.</dd> 
<dt><b>-no-absname</b></dt> 
<dd>Do not try to show absolute filenames in error messages.</dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add the given directory to the list of directories searched for source and compiled files. By default, the current directory is searched first, then the standard library directory. Directories added with <b>-I</b> are searched after the current directory, in the order in which they were given on the command line, but before the standard library directory.</dd>
<dd>If the given directory starts with <b>+</b>, it is taken relative to the standard library directory. For instance, <b>-I +compiler-libs</b> adds the subdirectory <b>compiler-libs</b> of the standard library to the search path.</dd> 
 
<dd>Directories can also be added to the search path once the toplevel is running with the <b>#directory</b> directive.</dd></dl>
<dl> 
<dt><b>-init</b><i> file</i></dt> 
<dd>Load the given file instead of the default initialization file. See the &quot;Initialization file&quot; section below.</dd> 
<dt><b>-labels</b></dt> 
<dd>Labels are not ignored in types, labels may be used in applications, and labelled parameters can be given in any order. This is the default.</dd> 
<dt><b>-no-app-funct</b></dt> 
<dd>Deactivates the applicative behaviour of functors. With this option, each functor application generates new types in its result and applying the same functor twice to the same argument yields two incompatible structures.</dd> 
<dt><b>-noassert</b></dt> 
<dd>Do not compile assertion checks. Note that the special form <b>assert false</b> is always compiled because it is typed specially.</dd> 
<dt><b>-noinit</b></dt> 
<dd>Do not load any initialization file. See the &quot;Initialization file&quot; section below.</dd> 
<dt><b>-nolabels</b></dt> 
<dd>Ignore non-optional labels in types. Labels cannot be used in applications, and parameter order becomes strict.</dd> 
<dt><b>-noprompt</b></dt> 
<dd>Do not display any prompt when waiting for input.</dd> 
<dt><b>-nopromptcont</b></dt> 
<dd>Do not display the secondary prompt when waiting for continuation lines in multi-line inputs. This should be used e.g. when running <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1) in an <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) window.</dd> 
<dt><b>-nostdlib</b></dt> 
<dd>Do not include the standard library directory in the list of directories searched for source and compiled files.</dd> 
<dt><b>-open</b><i> module</i></dt> 
<dd>Opens the given module before starting the toplevel. If several <b>-open</b> options are given, they are processed in order, just as if the statements open! module1;; ... open! moduleN;; were input.</dd> 
<dt><b>-ppx</b><i> command</i></dt> 
<dd>After parsing, pipe the abstract syntax tree through the preprocessor <i>command</i>. The module <b>Ast_mapper</b>(3) implements the external interface of a preprocessor.</dd> 
<dt><b>-principal</b></dt> 
<dd>Check information path during type-checking, to make sure that all types are derived in a principal way. When using labelled arguments and/or polymorphic methods, this flag is required to ensure future versions of the compiler will be able to infer types correctly, even if internal algorithms change. All programs accepted in <b>-principal</b> mode are also accepted in the default mode with equivalent types, but different binary signatures, and this may slow down type checking; yet it is a good idea to use it once before publishing source code.</dd> 
<dt><b>-no-principal</b></dt> 
<dd>Do not check principality of type inference. This is the default.</dd> 
<dt><b>-rectypes</b></dt> 
<dd>Allow arbitrary recursive types during type-checking. By default, only recursive types where the recursion goes through an object type are supported.</dd> 
<dt><b>-no-rectypes</b></dt> 
<dd>Do no allow arbitrary recursive types during type-checking. This is the default.</dd> 
<dt><b>-safe-string</b></dt> 
<dd>Enforce the separation between types <b>string</b> and <b>bytes</b>, thereby making strings read-only. This is the default.</dd> 
<dt><b>-safer-matching</b></dt> 
<dd>Do not use type information to optimize pattern-matching. This allows to detect match failures even if a pattern-matching was wrongly assumed to be exhaustive. This only impacts GADT and polymorphic variant compilation.</dd> 
<dt><b>-short-paths</b></dt> 
<dd>When a type is visible under several module-paths, use the shortest one when printing the type's name in inferred interfaces and error and warning messages.</dd> 
<dt><b>-stdin</b></dt> 
<dd>Read the standard input as a script file rather than starting an interactive session.</dd> 
<dt><b>-strict-sequence</b></dt> 
<dd>Force the left-hand part of each sequence to have type unit.</dd> 
<dt><b>-no-strict-sequence</b></dt> 
<dd>Left-hand part of a sequence need not have type unit. This is the default.</dd> 
<dt><b>-unboxed-types</b></dt> 
<dd>When a type is unboxable (i.e. a record with a single argument or a concrete datatype with a single constructor of one argument) it will be unboxed unless annotated with <b>[@@ocaml.boxed]</b>.</dd> 
<dt><b>-no-unboxed-types</b></dt> 
<dd>When a type is unboxable it will be boxed unless annotated with <b>[@@ocaml.unboxed]</b>. This is the default.</dd> 
<dt><b>-unsafe</b></dt> 
<dd>Turn bound checking off on array and string accesses (the <b>v.(i)</b> and <b>s.[i]</b> constructs). Programs compiled with <b>-unsafe</b> are therefore slightly faster, but unsafe: anything can happen if the program accesses an array or string outside of its bounds.</dd> 
<dt><b>-unsafe-string</b></dt> 
<dd>Identify the types <b>string</b> and <b>bytes</b>, thereby making strings writable. This is intended for compatibility with old source code and should not be used with new software.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version string and exit.</dd> 
<dt><b>-vnum</b></dt> 
<dd>Print short version number and exit.</dd> 
<dt><b>-no-version</b></dt> 
<dd>Do not print the version banner at startup.</dd> 
<dt><b>-w</b><i> warning-list</i></dt> 
<dd>Enable or disable warnings according to the argument <i>warning-list</i>. See <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) for the syntax of the <i>warning-list</i> argument.</dd> 
<dt><b>-warn-error</b><i> warning-list</i></dt> 
<dd>Mark as fatal the warnings described by the argument <i>warning-list</i>. Note that a warning is not triggered (and does not trigger an error) if it is disabled by the <b>-w</b> option. See <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) for the syntax of the <i>warning-list</i> argument.</dd> 
<dt><b>-color</b><i> mode</i></dt> 
<dd>Enable or disable colors in compiler messages (especially warnings and errors). The following modes are supported: <p><b>auto</b> use heuristics to enable colors only if the output supports them (an ANSI-compatible tty terminal);</p> <p><b>always</b> enable colors unconditionally;</p> <p><b>never</b> disable color output.</p> <p>The environment variable &quot;OCAML_COLOR&quot; is considered if -color is not provided. Its values are auto/always/never as above.</p> <p>If -color is not provided, &quot;OCAML_COLOR&quot; is not set and the environment variable &quot;NO_COLOR&quot; is set, then color output is disabled. Otherwise, the default setting is <b>auto,</b> and the current heuristic checks that the &quot;TERM&quot; environment variable exists and is not empty or &quot;dumb&quot;, and that isatty(stderr) holds.</p>  </dd> 
<dt><b>-error-style</b><i> mode</i></dt> 
<dd>Control the way error messages and warnings are printed. The following modes are supported: <p><b>short</b> only print the error and its location;</p> <p><b>contextual</b> like &quot;short&quot;, but also display the source code snippet corresponding to the location of the error.</p> <p>The default setting is <b>contextual.</b></p> <p>The environment variable &quot;OCAML_ERROR_STYLE&quot; is considered if -error-style is not provided. Its values are short/contextual as above.</p>  </dd> 
<dt><b>-warn-help</b></dt> 
<dd>Show the description of all available warning numbers.</dd> 
<dt><b>-</b><i> file</i></dt> 
<dd>Use <i>file</i> as a script file name, even when it starts with a hyphen (-).</dd> 
<dt><b>-help</b> or <b>--help</b></dt> 
<dd>Display a short usage summary and exit.  </dd>
</dl> <h2>INITIALIZATION FILE</h2>
<p>When <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1) is invoked, it will read phrases from an initialization file before giving control to the user. The file read is the first found of:</p>
<dl> 
<dt>1.</dt> 
<dd><b>.ocamlinit</b> in the current directory;</dd> 
<dt>2.</dt> 
<dd><b>XDG_CONFIG_HOME/ocaml/init.ml</b>, if <b>XDG_CONFIG_HOME</b> is an absolute path;</dd> 
<dt>3.</dt> 
<dd>otherwise, on Unix, <b>HOME/ocaml/init.ml</b> or, on Windows, <b>ocaml\init.ml</b> under <b>LocalAppData</b> (e.g. <b>C:\Users\Bactrian\AppData\Local\ocaml\init.ml</b>);</dd> 
<dt>4.</dt> 
<dd><b>ocaml/init.ml</b> under any of the absolute paths in <b>XDG_CONFIG_DIRS</b>. Paths in <b>XDG_CONFIG_DIRS</b> are colon-delimited on Unix, and semicolon-delimited on Windows;</dd> 
<dt>5.</dt> 
<dd>if <b>XDG_CONFIG_DIRS</b> contained no absolute paths, <b>/usr/xdg/ocaml/init.ml</b> on Unix or, <b>ocaml\init.ml</b> under any of <b>LocalAppData</b> (e.g. <b>C:\Users\Bactrian\AppData\Local</b>), <b>RoamingAppData</b> (e.g. <b>C:\Users\Bactrian\AppData\Roaming</b>), or <b>ProgramData</b> (e.g. <b>C:\ProgramData</b>) on Windows;</dd> 
<dt>6.</dt> 
<dd><b>HOME/.ocamlinit</b>, if <b>HOME</b> is non-empty; <p>You can specify a different initialization file by using the <b>-init</b><i> file</i> option, and disable initialization files by using the <b>-noinit</b> option.</p> <p>Note that you can also use the <b>#use</b> directive to read phrases from a file.</p>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>OCAMLTOP_UTF_8</b></dt> 
<dd>When printing string values, non-ascii bytes (&gt;0x7E) are printed as decimal escape sequence if <b>OCAMLTOP_UTF_8</b> is set to false. Otherwise they are printed unescaped.</dd> 
<dt><b>TERM</b></dt> 
<dd>When printing error messages, the toplevel system attempts to underline visually the location of the error. It consults the TERM variable to determines the type of output terminal and look up its capabilities in the terminal database.</dd> 
<dt><b>XDG_CONFIG_HOME HOME XDG_CONFIG_DIRS</b></dt> 
<dd>See <b>INITIALIZATION FILE</b> above.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1), <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1), <b><a href="/docs/linux/man/1-ocamlrun/">ocamlrun</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;The toplevel system&quot;.</p>
