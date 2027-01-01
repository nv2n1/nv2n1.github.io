---
title: "Ccomp(3)"
name: "ccomp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ccomp/"
description: "Ccomp – Compiling C files and building C libraries"
---

<p>Ccomp – Compiling C files and building C libraries</p> <h2>Module</h2>
<p>Module Ccomp</p> <h2>Documentation</h2>
<p>Module <b>Ccomp</b> <br/> : <b>sig end</b></p>

<p>Compiling C files and building C libraries</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val command</i> : <b>string -&gt; int</b></p>

<p><i>val run_command</i> : <b>string -&gt; unit</b></p>

<p><i>val compile_file</i> : <b>?output:string -&gt; ?opt:string -&gt; ?stable_name:string -&gt; string -&gt; int</b></p>

<p><i>val create_archive</i> : <b>string -&gt; string list -&gt; int</b></p>

<p><i>val quote_files</i> : <b>response_files:bool -&gt; string list -&gt; string</b></p>

<p><i>val quote_optfile</i> : <b>string option -&gt; string</b></p>

<p><i>type link_mode</i> = <br/> | Exe <br/> | Dll <br/> | MainDll <br/> | Partial</p>

<p><i>val call_linker</i> : <b>link_mode -&gt; string -&gt; string list -&gt; string -&gt; int</b></p>
