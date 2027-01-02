---
title: "pastel-paint(1)"
name: "pastel-paint"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastel-paint/"
description: "pastel-paint – Print colored text using ANSI escape sequences"
---

<p>pastel-paint – Print colored text using ANSI escape sequences</p> <h2>SYNOPSIS</h2>
<pre><code>pastel paint [-o|--on] [-b|--bold] [-i|--italic] [-u|--underline] [-n|--no-newline] [-h|--help] &lt;color&gt; [text]</code></pre><h2>DESCRIPTION</h2>
<p>Print colored text using ANSI escape sequences</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--on</b> <i>&lt;bg-color&gt;</i></dt> 
<dd>Use the specified background color</dd> 
<dt><b>-b</b>, <b>--bold</b></dt> 
<dd>Print the text in bold face</dd> 
<dt><b>-i</b>, <b>--italic</b></dt> 
<dd>Print the text in italic font</dd> 
<dt><b>-u</b>, <b>--underline</b></dt> 
<dd>Draw a line below the text</dd> 
<dt><b>-n</b>, <b>--no-newline</b></dt> 
<dd>Do not print a trailing newline character</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>&lt;<i>color</i>&gt;</dt> 
<dd>The foreground color. Use '-' to read the color from STDIN.</dd> 
<dt>[<i>text</i>]</dt> 
<dd>The text to be printed in color. If no argument is given, the input is read from STDIN.</dd>
</dl>
