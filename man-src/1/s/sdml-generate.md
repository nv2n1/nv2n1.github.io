---
title: "sdml-generate(1)"
name: "sdml-generate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-generate/"
description: "sdml generate – Generate content using Tera templates"
---

<p>sdml generate – Generate content using Tera templates</p> <h2>SYNOPSIS</h2>
<pre><code>sdml generate [OPTIONS] --template-name &lt;TEMPLATE_NAME&gt; [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Generate content using Tera templates</p> <h3>Arguments:</h3>
<dl> 
<dt>[MODULE]</dt> 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</dt> 
<dd>File name to write to, or '-' to write to stdout [default: <b>-]</b></dd> 
<dt><b>-i</b>, <b>--input</b> &lt;INPUT&gt;</dt> 
<dd>Input SDML file name to read from, or '-' to read from stdin [default: <b>-]</b></dd> 
<dt><b>-g</b>, <b>--template-glob</b> &lt;TEMPLATE_GLOB&gt;</dt> 
<dd>A file glob for loading templates [default: templates/**/*.md]</dd> 
<dt><b>-n</b>, <b>--template-name</b> &lt;TEMPLATE_NAME&gt;</dt> 
<dd>The file name (not path) to the initial template</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl>
