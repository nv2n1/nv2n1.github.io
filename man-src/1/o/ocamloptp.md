---

title: "ocamloptp(1)"
name: "ocamloptp"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamloptp/"
description: "ocamlcp, ocamloptp – The OCaml profiling compilers"
---

<p>ocamlcp, ocamloptp – The OCaml profiling compilers</p>
 <h2>SYNOPSIS</h2>
<p>ocamlcp [ ocamlc options ] [ -P flags ] filename ...</p><p>ocamloptp [ ocamlopt options ] [ -P flags ] filename ...</p><h2>DESCRIPTION</h2>
<p>The <b>ocamlcp</b> and <b>ocamloptp</b> commands are front-ends to <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) and <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) that instrument the source code, adding code to record how many times functions are called, branches of conditionals are taken, etc. Execution of instrumented code produces an execution profile in the file ocamlprof.dump, which can be read using <b><a href="/docs/linux/man/1-ocamlprof/">ocamlprof</a></b>(1).</p>
<p><b>ocamlcp</b> accepts the same arguments and options as <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) and <b>ocamloptp</b> accepts the same arguments and options as <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1). There is only one exception: in both cases, the <b>-pp</b> option is not supported. If you need to preprocess your source files, you will have to do it separately before calling <b>ocamlcp</b> or <b>ocamloptp</b>.</p>
 <h2>OPTIONS</h2>
<p>In addition to the <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) or <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) options, <b>ocamlcp</b> and <b>ocamloptp</b> accept one option to control the kind of profiling information, the <b>-P</b><i> letters</i> option. The <i>letters</i> indicate which parts of the program should be profiled:</p>
<dl> 
<dt><b>a</b></dt> 
<dd>all options</dd> 
<dt><b>f</b></dt> 
<dd>function calls: a count point is set at the beginning of each function body</dd> 
<dt><b>i</b></dt> 
<dd><b>if</b> ... <b>then</b> ... <b>else</b>: count points are set in both <b>then</b> and <b>else</b> branches</dd> 
<dt><b>l</b></dt> 
<dd><b>while</b>, <b>for</b> loops: a count point is set at the beginning of the loop body</dd> 
<dt><b>m</b></dt> 
<dd><b>match</b> branches: a count point is set at the beginning of the body of each branch of a pattern-matching</dd> 
<dt><b>t</b></dt> 
<dd><b>try</b> ... <b>with</b> branches: a count point is set at the beginning of the body of each branch of an exception catcher  </dd>
</dl>
<p>For instance, compiling with <b>ocamlcp -P film</b> profiles function calls, <b>if</b> ... <b>then</b> ... <b>else</b> ..., loops, and pattern matching.</p>
<p>Calling <b><a href="/docs/linux/man/1-ocamlcp/">ocamlcp</a></b>(1) or <b><a href="/docs/linux/man/1-ocamloptp/">ocamloptp</a></b>(1) without the <b>-P</b> option defaults to <b>-P</b> fm<b>,</b> meaning that only function calls and pattern matching are profiled.</p>
<p>Note: for compatibility with previous versions, <b><a href="/docs/linux/man/1-ocamlcp/">ocamlcp</a></b>(1) also accepts the option <b>-p</b> with the same argument and meaning as <b>-P</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1), <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1), <b><a href="/docs/linux/man/1-ocamlprof/">ocamlprof</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;Profiling&quot;.</p>
