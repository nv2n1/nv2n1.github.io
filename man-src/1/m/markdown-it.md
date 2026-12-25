---
title: "markdown-it(1)"
name: "markdown-it"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown-it/"
description: "markdown-it – parse Markdown and write HTML"
---

<p>markdown-it – parse Markdown and write HTML</p> <h2>SYNOPSIS</h2>
<p>markdown-it [OPTIONS] [FILE...]</p><p>markdown-it --stdin [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>markdown-it</b> converts Markdown to HTML using markdown-it-py.</p>
<p>With one or more <i>FILE</i> arguments, each file is read and rendered to standard output.</p>
<p>With <b>--stdin</b> set, Markdown is read from standard input and rendered to standard output.</p>
<p>Without files and without <b>--stdin,</b> <b>markdown-it</b> starts interactive mode (REPL-style input).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--stdin</b></dt> 
<dd>Read Markdown from standard input.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help text and exit.</dd>
</dl> <h2>SAFE USAGE</h2>
<p>To use <b>markdown-it</b> as a non-interactive filter, always pass <b>--stdin</b>.</p>
<p>Do not rely on implicit stdin redirection such as:</p>

<p><b>markdown-it &lt; input.md</b></p>
<p>That form enters interactive mode, writes prompts to standard output, and can produce unexpected HTML output.</p>
<p>Use this instead:</p>

<p><b>markdown-it --stdin &lt; input.md &gt; output.html</b></p> <h2>EXAMPLES</h2>
<p>Render a file:</p>

<p><b>markdown-it README.md &gt; README.html</b></p>
<p>Render multiple files (concatenated output):</p>

<p><b>markdown-it header.md body.md footer.md &gt; page.html</b></p>
<p>Render piped input:</p>

<p><b>cat README.md | markdown-it --stdin &gt; README.html</b></p>
