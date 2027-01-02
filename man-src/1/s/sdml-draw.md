---
title: "sdml-draw(1)"
name: "sdml-draw"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-draw/"
description: "sdml draw – Draw diagrams from a module."
---

<p>sdml draw – Draw diagrams from a module.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml draw [OPTIONS] --diagram &lt;DIAGRAM&gt; [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Draw diagrams from a module.</p>
<p>This command generates diagrams of a module with different perspectives.</p>
<p>- Concepts ::</p>
<p>- Entity-Relationship ::</p>
<p>- UML Class ::</p>
<p>The diagrams can be generated in jpeg, png, or svg image formats, or in their source form for further processing or inclusion in other documents.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--diagram</b> &lt;DIAGRAM&gt;</p>
<dl> 
 
<dd>Diagram kind to draw</dd> 
 
<dd>Possible values: - concepts: Concept Overview - entity-relationship: Entity Relationship - uml-class: UML Class</dd>
</dl>
<p><b>-c</b>, <b>--content-filter</b> &lt;CONTENT_FILTER&gt;</p>
<dl> 
 
<dd>File name for a content-filter specification (JSON)</dd>
</dl>
<p><b>-f</b>, <b>--output-format</b> &lt;OUTPUT_FORMAT&gt;</p>
<dl> 
 
<dd>Format for diagram result</dd> 
 
<dd>[possible values: source, jpeg, png, svg]</dd>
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
