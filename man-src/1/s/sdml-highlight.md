---
title: "sdml-highlight(1)"
name: "sdml-highlight"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-highlight/"
description: "sdml highlight – Syntax highlight a module source."
---

<p>sdml highlight – Syntax highlight a module source.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml highlight [OPTIONS] [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Syntax highlight a module source.</p>
<p>This</p>
<p>- Ansi (default) ::</p>
<p>- Html ::</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--output-format</b> &lt;OUTPUT_FORMAT&gt;</p>
<dl> 
 
<dd>Possible values: - ansi: ANSI escape for console - html: HTML pre-formatted element - html-standalone: HTML stand-alone document[default: ansi]</dd>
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
