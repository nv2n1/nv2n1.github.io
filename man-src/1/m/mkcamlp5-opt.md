---
title: "mkcamlp5.opt(1)"
name: "mkcamlp5-opt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkcamlp5-opt/"
description: "camlp5 – Pre-Precessor-Pretty-Printer for ocaml mkcamlp5 – Create custom camlp5 mkcamlp5.opt - Create custom camlp5 (native code) ocpp5 - Universal preprocessor"
---

<p>camlp5 – Pre-Precessor-Pretty-Printer for ocaml <br/> mkcamlp5 - Create custom camlp5 <br/> mkcamlp5.opt - Create custom camlp5 (native code) <br/> ocpp5 - Universal preprocessor</p>
 <h2>SYNOPSIS</h2>
<p>camlp5 [ load-options ] [--] [ other-options ] camlp5o [ load-options ] [--] [ other-options ] camlp5r [ load-options ] [--] [ other-options ] camlp5sch [ load-options ] [--] [ other-options ] camlp5o.cma camlp5r.cma camlp5sch.cma mkcamlp5 mkcamlp5.opt ocpp5 [ load-options ] file</p><p>camlp5o.opt [--] [ other-options ] camlp5r.opt [--] [ other-options ]</p><h2>DESCRIPTION</h2>
<p><b>camlp5</b> is a Pre-Processor-Pretty-Printer for OCaml, parsing a source file and printing some result on standard output.</p>
<p><b>camlp5o,</b> <b>camlp5r</b> and <b>camlp5sch</b> are versions of <b>camlp5</b> with some files already loaded (see further).</p>
<p><b>camlp5o.cma,</b> <b>camlp5r.cma</b> and <b>camlp5sch.cma</b> are files to be loaded in ocaml toplevel to use the camlp5 machinery</p>
<p><b>mkcamlp5</b> and <b>mkcamlp5.opt</b> creates camlp5 executables with almost the same options than ocamlmktop. See further.</p>
<p><b>ocpp5</b> is an universal preprocessor, treating any kind of source file, generating the same text with the possible quotations expanded.</p>
<p><b>camlp5o.opt</b> and <b>camlp5r.opt</b> are versions of camlp5o and camlp5r compiled by the native-code compiler ocamlopt. They are faster but not extensible. And they are not available in all installations of camlp5.</p>
 <h2>LOAD OPTIONS</h2>
<p>The load options select parsing and printing actions recorded in OCaml object files (ending with .cmo or .cma). Several usage of these options are authorized. They must precede the other options.</p>

<p>An optional <b>--</b> may end the load options.</p>

<dl> 
<dt><b>-I </b><i>directory</i></dt> 
<dd>Add <i>directory</i> in the search path for files loaded. Unless the option -nolib is used, the camlp5 library directory is appended to the path. Warning: there is no automatic search in the current directory: add &quot;-I .&quot; for this.</dd> 
<dt><b>-where</b></dt> 
<dd>Print camlp5 library directory name and exit.</dd> 
<dt><b>-nolib</b></dt> 
<dd>No automatic search for objects files in camlp5 library directory.</dd> 
<dt><b>object-file</b></dt> 
<dd>The file is loaded in camlp5 core.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<p>The others options are:</p>

<dl> 
<dt><i>file</i></dt> 
<dd>Treat <i>file</i> as an interface file if it ends with .mli and as an implementation file if it ends with .ml.  </dd> 
<dt><b>-intf </b><i>file</i></dt> 
<dd>Treat <i>file</i> as an interface file, whatever its extension.</dd> 
<dt><b>-impl </b><i>file</i></dt> 
<dd>Treat <i>file</i> as an implementation file, whatever its extension.</dd> 
<dt><b>-unsafe</b></dt> 
<dd>Generate unsafe accesses to arrays and strings.</dd> 
<dt><b>-noassert</b></dt> 
<dd>Do not compile assertion checks.</dd> 
<dt><b>-verbose</b></dt> 
<dd>More verbose in parsing errors.</dd> 
<dt><b>-QD </b><i>file</i></dt> 
<dd>Dump in <i>file</i> in case of syntax error in the result of a quotation expansion.</dd> 
<dt><b>-o </b><i>out-file</i></dt> 
<dd>Print the result on out-file instead of standard output. File is opened with open_out_bin (see OCaml library Pervasives).</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-help</b></dt> 
<dd>Print the available options and exit. This print includes the options possibly added by the loaded object files.  </dd>
</dl>
<p>The others options can be extended by loaded object files. The provided files add the following options:</p>

<dl> 
<dt><b>-l </b><i>line-length</i></dt> 
<dd>Added by pr_o.cmo and pr_r.cmo: set the line length (default 78).</dd> 
<dt><b>-sep </b><i>string</i></dt> 
<dd>Added by pr_o.cmo and pr_r.cmo: print this string between phrases instead of comments.</dd> 
<dt><b>-no_ss</b></dt> 
<dd>Added by pr_o.cmo: do not print double semicolons</dd> 
<dt><b>-D </b><i>ident</i></dt> 
<dd>Added by pa_macro.cmo: define the ident.</dd> 
<dt><b>-U </b><i>ident</i></dt> 
<dd>Added by pa_macro.cmo: undefine the ident.  </dd>
</dl> <h2>PROVIDED FILES</h2>
<p>These files are installed in the directory /usr/lib/aarch64-linux-gnu/ocaml/5.4.1/camlp5.</p>

<p>Parsing files:</p>
<pre>	pa_r.cmo: revised syntax
	pa_rp.cmo: streams and parsers
	pa_lexer.cmo: lexers
	pa_o.cmo: normal syntax
	pa_op.cmo: streams and parsers
	pa_oop.cmo: streams and parsers (without code optimization)
	pa_scheme.cmo: scheme syntax
	pa_extend.cmo: syntax extension for grammars
	pa_extfold.cmo: extension of pa_extend with FOLD0 and FOLD1
	pa_extfun.cmo: syntax extension for extensible functions
	pa_extprint.cmo: syntax extensions for extensible printers
	pa_pprintf.cmo: syntax extension for pprintf statement
	pa_fstream.cmo: syntax extension for functional streams
	pa_macro.cmo: add macros (ifdef, define) like in C
	pa_lefteval.cmo: left-to-right evaluation of parameters
	pa_pragma.cmo: directive #pragma</pre>
<p>Printing files:</p>
<pre>	pr_r.cmo: revised syntax without objects and labels
	pr_ro.cmo: revised syntax for objects and labels
	pr_rp.cmo: try to rebuild streams and parsers syntax
	pr_o.cmo: normal syntax
	pr_op.cmo: try to rebuild streams and parsers syntax
	pr_scheme.cmo: Scheme syntax
	pr_schemep.cmo: try to rebuild streams and parsers syntax
	pr_extend.cmo: try to rebuild EXTEND statements
	pr_extfun.cmo: try to rebuild extfun statements
	pr_extprint.cmo: try to rebuild EXTEND_PRINTER statements
	pr_dump.cmo: dump syntax tree for ocaml compiler
	pr_depend.cmo: file dependencies
	pr_null.cmo: no output</pre>
<p>Quotation expanders:</p>
<pre>	q_MLast.cmo: syntax tree nodes (in revised syntax)
	q_ast.cmo: syntax tree nodes in user full syntax
	q_phony.cmo: keeping quotations for pretty printing</pre>
<p>The command <b>camlp5o</b> is a shortcut for:</p>
<pre>	camlp5 pa_o.cmo pa_op.cmo pr_dump.cmo</pre>
<p>The command <b>camlp5r</b> is a shortcut for:</p>
<pre>	camlp5 pa_r.cmo pa_rp.cmo pr_dump.cmo</pre>
<p>The command <b>camlp5sch</b> is a shortcut for:</p>
<pre>	camlp5 pa_scheme.cmo pr_dump.cmo</pre>
<p>The file <b>camlp5o.cma</b> can be loaded in the toplevel to start camlp5 with OCaml syntax.</p>
<p>The file <b>camlp5r.cma</b> can be loaded in the toplevel to start camlp5 with revised syntax.</p>
<p>The file <b>camlp5sch.cma</b> can be loaded in the toplevel to start camlp5 with Scheme syntax.</p>
 <h2>MKCAMLP5</h2>
<p><b>mkcamlp5</b> and <b>mkcamlp5.opt</b> creates camlp5 executables with almost the same options than ocamlmktop. The version <b>mkcamlp5.opt</b> can create native code executables, faster but not extensible.</p>
<p>For mkcamlp5, the interfaces to be visible must be explicitly added in the command line as &quot;.cmi&quot; files. For example, how to add the the OCaml module &quot;str&quot;:</p>
<pre>	mkcamlp5 -custom str.cmi str.cma -cclib -lstr -o camlp5str</pre> <h2>ENVIRONMENT VARIABLE</h2>
<p>The following environment variable is also consulted:</p>

<dl> 
<dt><b>CAMLP5PARAM</b></dt> 
<dd>Set the grammars parsing algorithm parameters. This variable must be a sequence of parameter specifications. A parameter specification is a letter optionally followed by an = and a value. There are four possible parameters:  </dd> 
<dt><b>b</b> (backtrack)</dt> 
<dd>Set the backtrack algorithm as default.</dd> 
<dt><b>t</b> (trace)</dt> 
<dd>Trace symbols (terminals and non-terminals) while parsing with backtracking.</dd> 
<dt><b>y</b> (trace-stalling)</dt> 
<dd>In backtracking, trace the advance in the input stream (number of unfrozen tokens) and the possible stalling (number of tokens tests).</dd> 
<dt><b>l</b> (maximum-stalling)</dt> 
<dd>Set the maximum stalling value.  </dd>
</dl> <h2>FILES</h2>
<p>Library directory of camlp5 in the present installation: <br/> /usr/lib/aarch64-linux-gnu/ocaml/5.4.1/camlp5</p>
 <h2>SEE ALSO</h2>
<p>Camlp5 - Reference Manual <br/> <a href="/docs/linux/man/1-ocamlc/">ocamlc</a>(1), <a href="/docs/linux/man/1-ocaml/">ocaml</a>(1), <a href="/docs/linux/man/1-ocamlmktop/">ocamlmktop</a>(1).</p>
 <h2>AUTHOR</h2>
<p>Daniel de Rauglaudre, INRIA Rocquencourt.</p>
