---
title: "jsonnet(1)"
name: "jsonnet"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jsonnet/"
description: "Jsonnet – Jsonnet data templating language interpreter"
---

<p>Jsonnet – Jsonnet data templating language interpreter</p> <h2>DESCRIPTION</h2>
<p>Jsonnet commandline interpreter v0.22.0</p>
<p>jsonnet {&lt;option&gt;} &lt;filename&gt;</p> <h3>Available options:</h3>
<dl> 
<dt><b>-h</b> / <b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-e</b> / <b>--exec</b></dt> 
<dd>Treat filename as code</dd> 
<dt><b>-J</b> / <b>--jpath</b> &lt;dir&gt;</dt> 
<dd>Specify an additional library search dir (right-most wins)</dd>
</dl>
<p><b>-o</b> / <b>--output-file</b> &lt;file&gt; Write to the output file rather than stdout</p>
<dl> 
<dt><b>-m</b> / <b>--multi</b> &lt;dir&gt;</dt> 
<dd>Write multiple files to the directory, list files on stdout</dd> 
<dt><b>-y</b> / <b>--yaml-stream</b></dt> 
<dd>Write output as a YAML stream of JSON documents</dd> 
<dt><b>-S</b> / <b>--string</b></dt> 
<dd>Expect a string, manifest as plain text</dd> 
<dt><b>--no-trailing-newline</b></dt> 
<dd>Do not add a trailing newline to the output</dd> 
<dt><b>-s</b> / <b>--max-stack</b> &lt;n&gt;</dt> 
<dd>Number of allowed stack frames</dd> 
<dt><b>-t</b> / <b>--max-trace</b> &lt;n&gt;</dt> 
<dd>Max length of stack trace before cropping</dd> 
<dt><b>--gc-min-objects</b> &lt;n&gt;</dt> 
<dd>Do not run garbage collector until this many</dd>
</dl>
<p><b>--gc-growth-trigger</b> &lt;n&gt; Run garbage collector after this amount of object growth</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version</dd>
</dl>
<p>Available options for specifying values of 'external' variables: Provide the value as a string:</p>
<dl> 
<dt><b>-V</b> / <b>--ext-str</b> &lt;var&gt;[=&lt;val&gt;]</dt> 
<dd>If &lt;val&gt; is omitted, get from environment var &lt;var&gt;</dd>
</dl>
<p><b>--ext-str-file</b> &lt;var&gt;=&lt;file&gt; Read the string from the file</p> <h3>Provide a value as Jsonnet code:</h3>
<dl> 
<dt><b>--ext-code</b> &lt;var&gt;[=&lt;code&gt;]</dt> 
<dd>If &lt;code&gt; is omitted, get from environment var &lt;var&gt;</dd>
</dl>
<p><b>--ext-code-file</b> &lt;var&gt;=&lt;file&gt; Read the code from the file</p>
<p>Available options for specifying values of 'top-level arguments': Provide the value as a string:</p>
<dl> 
<dt><b>-A</b> / <b>--tla-str</b> &lt;var&gt;[=&lt;val&gt;]</dt> 
<dd>If &lt;val&gt; is omitted, get from environment var &lt;var&gt;</dd>
</dl>
<p><b>--tla-str-file</b> &lt;var&gt;=&lt;file&gt; Read the string from the file</p> <h3>Provide a value as Jsonnet code:</h3>
<dl> 
<dt><b>--tla-code</b> &lt;var&gt;[=&lt;code&gt;]</dt> 
<dd>If &lt;code&gt; is omitted, get from environment var &lt;var&gt;</dd>
</dl>
<p><b>--tla-code-file</b> &lt;var&gt;=&lt;file&gt; Read the code from the file</p>
<p>Environment variables: JSONNET_PATH is a colon (semicolon on Windows) separated list of directories added in reverse order before the paths specified by <b>--jpath</b> (i.e. left-most wins) E.g. JSONNET_PATH=a:b jsonnet <b>-J</b> c <b>-J</b> d is equivalent to: JSONNET_PATH=d:c:a:b jsonnet jsonnet <b>-J</b> b <b>-J</b> a <b>-J</b> c <b>-J</b> d</p>
<p>In all cases: &lt;filename&gt; can be - (stdin) Multichar options are expanded e.g. <b>-abc</b> becomes <b>-a</b> <b>-b</b> <b>-c</b>. The <b>--</b> option suppresses option processing for subsequent arguments. Note that since filenames and jsonnet programs can begin with -, it is advised to use <b>--</b> if the argument is unknown, e.g. jsonnet <b>--</b> &quot;$FILENAME&quot;.</p>
