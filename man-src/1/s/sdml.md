---
title: "sdml(1)"
name: "sdml"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml/"
description: "sdml – Rust CLI for Simple Domain Modeling Language (SDML)"
---

<p>sdml – Rust CLI for Simple Domain Modeling Language (SDML)</p> <h2>SYNOPSIS</h2>
<pre><code>sdml [OPTIONS] &lt;COMMAND&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Rust CLI for Simple Domain Modeling Language (SDML)</p> <h3>Commands:</h3>
<dl> 
<dt>convert</dt> 
<dd>Convert a module into an alternate representation</dd> 
<dt>deps</dt> 
<dd>Show a module's imported dependencies</dd> 
<dt>doc</dt> 
<dd>Produce structured documentation for a module</dd> 
<dt>doc-book</dt> 
<dd>Produce structured documentation for a set of modules</dd> 
<dt>draw</dt> 
<dd>Draw diagrams from a module</dd> 
<dt>generate</dt> 
<dd>Generate content using Tera templates</dd> 
<dt>highlight</dt> 
<dd>Syntax highlight a module source</dd> 
<dt>tags</dt> 
<dd>Extract tags from a module</dd> 
<dt>validate</dt> 
<dd>Validate that a module is correct</dd> 
<dt>versions</dt> 
<dd>Show tool and library versions</dd> 
<dt>view</dt> 
<dd>View formatted module source</dd> 
<dt>help</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--log-filter</b> &lt;LOG_FILTER&gt;</p>
<dl> 
 
<dd>Level of logging to enable</dd> 
 
<dd>Possible values: - none: Turn off all logging - errors: Enable error logging only - warnings: Enable warnings and above - information: Enable information and above - debugging: Enable debugging and above - tracing: Enable tracing (ALL) and above</dd> 
 
<dd>[default: none]</dd>
</dl>
<p><b>--no-color</b></p>
<dl> 
 
<dd>Turn off color for code emitters</dd> 
 
<dd>[env: NO_COLOR=]</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>
