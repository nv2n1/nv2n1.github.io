---

title: "ocamlmklib(1)"
name: "ocamlmklib"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlmklib/"
description: "ocamlmklib – generate libraries with mixed C / Caml code."
---

<p>ocamlmklib – generate libraries with mixed C / Caml code.</p> <h2>SYNOPSIS</h2>
<pre><code>ocalmklib [options] files</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ocamlmklib</b> command facilitates the construction of libraries containing both Caml code and C code, and usable both in static linking and dynamic linking modes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-cclib </b><i>lib</i></dt> 
<dd>C library passed to ocamlc <b>-a</b> or <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) <b>-a</b> only.</dd> 
<dt><b>-ccopt </b><i>opt</i></dt> 
<dd>C option passed to <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1) <b>-a</b> or <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1) <b>-a</b> only.</dd> 
<dt><b>-custom</b></dt> 
<dd>Disable dynamic loading.</dd> 
<dt><b>-dllpath </b><i>dir</i></dt> 
<dd>Add <i>dir</i> to the run-time search path for DLLs.</dd> 
<dt><b>-I </b><i>dir</i></dt> 
<dd>Add <i>dir</i> to the path searched for Caml object files.</dd> 
<dt><b>-failsafe</b></dt> 
<dd>Fall back to static linking if DLL construction failed.</dd> 
<dt><b>-ldopt opt</b></dt> 
<dd>C option passed to the shared linker only.</dd> 
<dt><b>-linkall</b></dt> 
<dd>Build Caml archive with link-all behavior.</dd> 
<dt><b>-l</b><i>lib</i></dt> 
<dd>Specify a dependent C library.</dd> 
<dt><b>-L</b><i>dir</i></dt> 
<dd>Add <i>dir</i> to the path searched for C libraries.</dd> 
<dt><b>-ocamlc </b><i>cmd</i></dt> 
<dd>Use <i>cmd</i> in place of <b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1).</dd> 
<dt><b>-ocamlopt </b><i>cmd</i></dt> 
<dd>Use <i>cmd</i> in place of <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1).</dd> 
<dt><b>-o </b><i>name</i></dt> 
<dd>Generated Caml library is named <i>name</i>.cma or <i>name</i>.cmxa.</dd> 
<dt><b>-oc </b><i>name</i></dt> 
<dd>Generated C library is named dll<i>name</i>.so or lib<i>name</i>.a.</dd> 
<dt><b>-rpath </b><i>dir</i></dt> 
<dd>Same as <b>-dllpath</b> <i>dir</i>.</dd> 
<dt><b>-R</b><i>dir</i></dt> 
<dd>Same as <b>-rpath</b>.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print commands before executing them.</dd> 
<dt><b>-Wl</b>, <b>-rpath </b><i>dir</i></dt> 
<dd>Same as <b>-dllpath</b> <i>dir</i>.</dd> 
<dt><b>-Wl</b>, <b>-rpath -Wl </b><i>dir</i></dt> 
<dd>Same as <b>-dllpath</b> <i>dir</i>.</dd> 
<dt><b>-Wl</b>, <b>-R</b><i>dir</i></dt> 
<dd>Same as <b>-dllpath</b> <i>dir</i>.</dd> 
<dt><b>-F</b><i>dir</i></dt> 
<dd>Specify a framework directory (MacOSX).</dd> 
<dt><b>-framework </b><i>name</i></dt> 
<dd>Use framework <i>name</i> (MacOSX).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamlc/">ocamlc</a></b>(1), <b><a href="/docs/linux/man/1-ocamlopt/">ocamlopt</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Samuel Mimram &lt;samuel.mimram@ens-lyon.org&gt;, for the Debian project (but may be used by others).</p>
