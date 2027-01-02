---
title: "sdml-doc(1)"
name: "sdml-doc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-doc/"
description: "sdml doc – Produce structured documentation for a module."
---

<p>sdml doc – Produce structured documentation for a module.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml doc [OPTIONS] [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Produce structured documentation for a module.</p>
<p>This command creates structured documentation for a module, and includes annotations, constraints and all definition types. The generated documentation also include diagrams and dependency graphs.</p>
<p>- Org-Mode (default) :: Create an Emacs org-mode formatted file. This format allows all content to be written into a single file with export options to HTML, LaTeX, Word, PDF and more.</p>
<p>- Markdown :: Create a markdown formatted file, this file uses GitHub-flavored markdown to allow for some better content formatting than CommonMark.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--output-format</b> &lt;OUTPUT_FORMAT&gt;</p>
<dl> 
 
<dd>Possible values: - markdown: Markdown - org-mode: Emacs org-mode[default: org-mode]</dd>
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
