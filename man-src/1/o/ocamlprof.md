---

title: "ocamlprof(1)"
name: "ocamlprof"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlprof/"
description: "ocamlprof – The OCaml profiler"
---

<p>ocamlprof – The OCaml profiler</p>
 <h2>SYNOPSIS</h2>
<pre><code>ocamlprof [ options ] filename ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ocamlprof</b> command prints execution counts gathered during the execution of a OCaml program instrumented with <b><a href="/docs/linux/man/1-ocamlcp/">ocamlcp</a></b>(1).</p>
<p>It produces a source listing of the program modules given as arguments where execution counts have been inserted as comments. For instance,</p>
<p><b>ocamlprof foo.ml</b></p>
<p>prints the source code for the foo module, with comments indicating how many times the functions in this module have been called. Naturally, this information is accurate only if the source file has not been modified since the profiling execution took place.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> dumpfile</i></dt> 
<dd>Specifies an alternate dump file of profiling information.</dd> 
<dt><b>-F</b><i> string</i></dt> 
<dd>Specifies an additional string to be output with profiling information. By default, <b><a href="/docs/linux/man/1-ocamlprof/">ocamlprof</a></b>(1) will annotate programs with comments of the form <b>(*</b><i> n </i><b>*)</b> where <i>n</i> is the counter value for a profiling point. With option <b>-F</b><i> s</i> the annotation will be <b>(*</b><i> sn </i><b>*)</b></dd> 
<dt><b>-impl</b><i> filename</i></dt> 
<dd>Compile the file <i>filename</i> as an implementation file, even if its extension is not .ml.</dd> 
<dt><b>-intf</b><i> filename</i></dt> 
<dd>Compile the file <i>filename</i> as an interface file, even if its extension is not .mli.</dd> 
<dt><b>-keywords</b><i> version+list</i></dt> 
<dd>Set keywords according to the <i>version+list</i> specification.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version string and exit.</dd> 
<dt><b>-vnum</b></dt> 
<dd>Print short version number and exit.</dd> 
<dt><b>-help</b> or <b>--help</b></dt> 
<dd>Display a short usage summary and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlcp/">ocamlcp</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;Profiling&quot;.</p>
