---

title: "ocamlmktop(1)"
name: "ocamlmktop"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlmktop/"
description: "ocamlmktop – Building custom toplevel systems"
---

<p>ocamlmktop – Building custom toplevel systems</p>
 <h2>SYNOPSIS</h2>
<pre><code>ocamlmktop [ -v|-version|-vnum ] [
    -cclib libname ] [ -ccopt option ] [
    -custom ] [ -o exec-file ] [ -I lib-dir ]
    filename ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/1-ocamlmktop/">ocamlmktop</a></b>(1) command builds OCaml toplevels that contain user code preloaded at start-up. The <b><a href="/docs/linux/man/1-ocamlmktop/">ocamlmktop</a></b>(1) command takes as argument a set of <i>x</i>.cmo and <i>x</i>.cma files, and links them with the object files that implement the OCaml toplevel. If the <b>-custom</b> flag is given, C object files and libraries (.o and .a files) can also be given on the command line and are linked in the resulting toplevel.</p>
 <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocamlmktop/">ocamlmktop</a></b>(1).</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print the version string of the compiler and exit.</dd> 
<dt><b>-vnum</b> or <b>-version</b></dt> 
<dd>Print the version number of the compiler in short form and exit.</dd> 
<dt><b>-cclib -l</b><i>libname</i></dt> 
<dd>Pass the <b>-l</b><i>libname</i> option to the C linker when linking in ``custom runtime'' mode (see the corresponding option for <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</dd> 
<dt><b>-ccopt</b></dt> 
<dd>Pass the given option to the C compiler and linker, when linking in ``custom runtime'' mode. See the corresponding option for <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</dd> 
<dt><b>-custom</b></dt> 
<dd>Link in ``custom runtime'' mode. See the corresponding option for <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</dd> 
<dt><b>-I</b><i> directory</i></dt> 
<dd>Add the given directory to the list of directories searched for compiled interface files (.cmo and .cma).</dd> 
<dt><b>-o</b><i> exec-file</i></dt> 
<dd>Specify the name of the toplevel file produced by the linker. The default is is <b>a.out</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</p>
