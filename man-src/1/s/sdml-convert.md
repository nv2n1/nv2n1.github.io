---
title: "sdml-convert(1)"
name: "sdml-convert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-convert/"
description: "sdml convert – Convert a module into an alternate representation."
---

<p>sdml convert – Convert a module into an alternate representation.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml convert [OPTIONS] --output-format &lt;OUTPUT_FORMAT&gt; [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Convert a module into an alternate representation.</p>
<p>This command allows the conversion of a module from the SDML surface syntax into one of a number of alternate representations.</p>
<p>- RDF :: This uses the surface to RDF mapping defined in the SDML Language Reference. The mapping is normative and stable.</p>
<p>- JSON :: This is a direct representation of the in-memory model in the Rust package `sdml_core` in JSON. This mapping is non-normative and may change according to any model structure change.</p>
<p>- S-Expression :: This is a debugging representation, and supported as the underlying tree-sitter library uses s-expressions as a parse-tree visualization.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--output-format</b> &lt;OUTPUT_FORMAT&gt;</p>
<dl> 
 
<dd>Possible values: - json: JSON - json-pretty: Pretty-printed JSON - rdf: RDF Abstract Model - s-expr: S-Expressions</dd>
</dl>
<p><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</p>
<dl> 
 
<dd>File name to write to, or '-' to write to stdout</dd> 
 
<dd>[default: <b>-]</b></dd>
</dl>
<p><b>-i</b>, <b>--input</b> &lt;INPUT&gt;</p>
<dl> 
 
<dd>Input SDML file name to read from, or '-' to read from stdin</dd> 
 
<dd>[default: <b>-]</b></dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>
