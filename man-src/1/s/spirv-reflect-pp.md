---
title: "spirv-reflect-pp(1)"
name: "spirv-reflect-pp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spirv-reflect-pp/"
description: "spirv-reflect-pp – SPIRV-Reflect"
---

<p>spirv-reflect-pp – SPIRV-Reflect</p> <h2>SYNOPSIS</h2>
<pre><code>spirv-reflect [OPTIONS] path/to/SPIR-V/bytecode.spv</code></pre><h2>DESCRIPTION</h2>
<p>Prints a summary of the reflection data extracted from SPIR-V bytecode. Options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this message</dd> 
<dt><b>-o</b>,--output</dt> 
<dd>Print output to file. [default: stdout]</dd> 
<dt><b>-y</b>,--yaml</dt> 
<dd>Format output as YAML. [default: disabled]</dd> 
<dt><b>-v</b> VERBOSITY</dt> 
<dd>Specify output verbosity (YAML output only): 0: shader info, block variables, interface variables,</dd> 
<dt>descriptor bindings. No type descriptions. [default]</dt> 
<dd>1: Everything above, plus type descriptions. 2: Everything above, plus SPIR-V bytecode and all internal</dd> 
<dt>type descriptions. If you're not working on SPIRV-Reflect</dt> 
<dd>itself, you probably don't want this.</dd>
</dl>
<p><b>-e</b>,--entrypoint Prints entry points found in shader module. <b>-s</b>,--stage Prints Vulkan shader stages found in shader module. <b>-f</b>,--file Prints the source file found in shader module. <b>-fcb</b>,--flatten_cbuffers Flatten constant buffers on non-YAML output.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>spirv-reflect-pp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>spirv-reflect-pp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info spirv-reflect-pp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
