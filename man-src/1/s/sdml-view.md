---
title: "sdml-view(1)"
name: "sdml-view"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-view/"
description: "sdml view – View formatted module source."
---

<p>sdml view – View formatted module source.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml view [OPTIONS] [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>View formatted module source.</p>
<p>This command will generate source code from a module file, which at first seems redundant. However, this view provides levels of detail that allow for an overview of module definitions. The `--level` argument can be used to elide content and get an overview of a module.</p>
<p>- Definitions (default) :: Show only the definitions in the module, any definition body will be elided, for an overview of the module contents. Elided definitions are followed by `&quot;;; ...&quot;`.</p>
<p>```text ??? sdml view <b>--level</b> definitions <b>-i</b> examples/example.sdm module example &lt;https://example.com/api&gt; is</p>
<p>import [ dc xsd ]</p>
<p>datatype Uuid &lt;- sdml:string ;; ...</p>
<p>entity Example ;; ...</p>
<p>end ```</p>
<p>- Members :: Show definitions in the module and show the members of product types and variants of sum types but not their bodies if present.</p>
<p>```text ??? sdml view <b>--level</b> members <b>-i</b> examples/example.sdm module example &lt;https://example.com/api&gt; is</p>
<p>import [ dc xsd ]</p>
<p>datatype Uuid &lt;- sdml:string ;; ...</p>
<p>entity Example is version -&gt; Uuid name -&gt; sdml:string ;; ... end</p>
<p>end ```</p>
<p>- Full :: Show all contents of the module.</p>
<p>```text ??? sdml view <b>--level</b> full <b>-i</b> examples/example.sdm module example &lt;https://example.com/api&gt; is</p>
<p>import [ dc xsd ]</p>
<p>datatype Uuid &lt;- sdml:string is @xsd:pattern = &quot;[0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12}&quot; end</p>
<p>entity Example is version -&gt; Uuid name -&gt; sdml:string is @dc:description = &quot;the name of this thing&quot;@en end end</p>
<p>end ```</p>
<p>Indentation level can also be specified, although the default remains 2 spaces.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--level</b> &lt;LEVEL&gt;</p>
<dl> 
 
<dd>Possible values: - definitions: Top-level definitions, incomplete - members: Top-level definitions and members, incomplete - full: Full source[default: definitions]</dd>
</dl>
<p><b>-s</b>, <b>--indent-spaces</b> &lt;INDENT_SPACES&gt;</p>
<dl> 
 
<dd>Set the number of spaces for indentation</dd> 
 
<dd>[default: 2]</dd>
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
