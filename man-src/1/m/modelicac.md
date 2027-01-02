---
title: "modelicac(1)"
name: "modelicac"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modelicac/"
description: "modelicac – modelicac is a compiler for a subset of the Modelica language including parts of the 'equation' subset that can express relations between Real variable."
---

<p>modelicac – modelicac is a compiler for a subset of the Modelica language including parts of the 'equation' subset that can express relations between Real variable.</p> <h2>SYNOPSIS</h2>
<p>modelicac [-c] [-o &lt;outputfile&gt;] &lt;inputfile&gt; [-L &lt;directory&gt; | -hpath &lt;directory&gt; | -keep-all-variables | -jac | -no-parameter-removal | -no-simplifs | -only-outputs | -trace &lt;filename&gt; | -with-init-in &lt;init_input_file&gt; | -with-init-out &lt;init_output_file&gt; | -xml ]</p><pre><code>This manual page documents briefly the modelicac commands. Note that modelicac is only available on the platform which are supported by ocamlopt (ie amd64 hurd-i386 i386 powerpc sparc)</code></pre><h2>OPTIONS</h2>
<p>A complete list of options is included below.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Compile only, do not instantiate. Modelicac produces a &quot;*.moc&quot; file when invoked with that option.</dd> 
<dt><b>-o &lt;outputfile&gt;</b></dt> 
<dd>Set output file name to &lt;outputfile&gt; (this option also works with -c option but is somewhat useless because of the class name restrictions given above).</dd> 
<dt><b>-L &lt;directory&gt;</b></dt> 
<dd>Add &lt;directory&gt; to the list of directories to be searched when producing a C file (no effect when used with -c).</dd> 
<dt><b>-hpath &lt;directory&gt;</b></dt> 
<dd>Specify a path to be added to #include directives in the generated C code.</dd> 
<dt><b>-keep-all-variables</b></dt> 
<dd>Do not remove any variable from the initial system.</dd> 
<dt><b>-jac</b></dt> 
<dd>Generate analytic jacobian matrix code.</dd> 
<dt><b>-no-parameter-removal</b></dt> 
<dd>Do not remove any parameter</dd> 
<dt><b>-no-simplifs</b></dt> 
<dd>Same as -keep-all-variables -no-parameter-removal</dd> 
<dt><b>-only-outputs</b></dt> 
<dd>Generate code only for declared outputs (may have no effect depending on target)</dd> 
<dt><b>-trace &lt;filename&gt;</b></dt> 
<dd>Generate tracing information for external function calls into &lt;filename&gt;</dd> 
<dt><b>-with-init-in &lt;init_input_file&gt;</b></dt> 
<dd>Generate initialization code and use the given file to get input data (may have no effect depending on target)</dd> 
<dt><b>-with-init-out &lt;init_output_file&gt;</b></dt> 
<dd>Generate initialization code and use the given file to generate output data (may have no effect depending on target)</dd> 
<dt><b>-xml</b></dt> 
<dd>Generate an XML version of the model instead of target code</dd>
</dl> <h2>AUTHOR</h2>
<p>Modelicac was written by TNI-Valiosys and Imagineby.</p>
<p>This manual page was written by Sylvestre Ledru &lt;sylvestre@debian.org&gt;, and updated by Julien Puydt.</p>
