---

title: "ocamldebug(1)"
name: "ocamldebug"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamldebug/"
description: "ocamldebug – the OCaml source-level replay debugger."
---

<p>ocamldebug – the OCaml source-level replay debugger.</p> <h2>SYNOPSIS</h2>
<pre><code>ocamldebug [ options ] program [ arguments
    ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ocamldebug</b> is the OCaml source-level replay debugger.</p>
<p>Before the debugger can be used, the program must be compiled and linked with the <b>-g</b> option: all .cmo and .cma files that are part of the program should have been created with <b>ocamlc -g</b>, and they must be linked together with <b>ocamlc -g</b>.</p>
<p>Compiling with <b>-g</b> entails no penalty on the running time of programs: object files and bytecode executable files are bigger and take longer to produce, but the executable files run at exactly the same speed as if they had been compiled without <b>-g</b>.</p>
 <h2>OPTIONS</h2>
<p>A summary of options are included below. For a complete description, see the html documentation in the ocaml-doc package.</p>
<dl> 
<dt><b>-c</b><i> count</i></dt> 
<dd>Set the maximum number of simultaneously live checkpoints to <i>count</i>.</dd> 
<dt><b>-cd</b><i> dir</i></dt> 
<dd>Run the debugger program from the working directory <i>dir</i>, instead of the current working directory. (See also the <b>cd</b> command.)</dd> 
<dt><b>-emacs</b></dt> 
<dd>Tell the debugger it is executed under Emacs. (See <i>The OCaml user's manual</i> for information on how to run the debugger under Emacs.) Implies <b>-machine-readable</b>.</dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add <i>directory</i> to the list of directories searched for source files and compiled files. (See also the <b>directory</b> command.)</dd> 
<dt><b>-machine-readable</b></dt> 
<dd>Print information in a format more suitable for machines instead of human operators where applicable. For example, when describing a location in a program, such as when printing a backtrace, print the program counter and character offset in a file instead of the filename, line number, and character offset in that line.</dd> 
<dt><b>-s</b><i> socket</i></dt> 
<dd>Use <i>socket</i> for communicating with the debugged program. See the description of the command <b>set socket</b> in <i>The OCaml user's manual</i> for the format of <i>socket</i>.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version string and exit.</dd> 
<dt><b>-vnum</b></dt> 
<dd>Print short version number and exit.</dd> 
<dt><b>-help</b> or <b>--help</b></dt> 
<dd>Display a short usage summary and exit.  </dd>
</dl> <h2>INITIALIZATION FILE</h2>
<p>When <b><a href="/docs/linux/man/1-ocamldebug/">ocamldebug</a></b>(1) is invoked, it will read commands from an initialization file before giving control to the user. The default file is <b>.ocamldebug</b> in the current directory if it exists, otherwise <b>.ocamldebug</b> in the user's home directory.</p>
<p>Note that you can also use the <b>source file</b> command to read commands from a file.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1). <br/> <i>The OCaml user's manual</i>, chapter &quot;The debugger&quot;.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sven LUTHER &lt;luther@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
