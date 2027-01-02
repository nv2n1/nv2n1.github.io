---
title: "sdml-validate(1)"
name: "sdml-validate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdml-validate/"
description: "sdml validate – Validate that a module is correct."
---

<p>sdml validate – Validate that a module is correct.</p> <h2>SYNOPSIS</h2>
<pre><code>sdml validate [OPTIONS] [MODULE]</code></pre><h2>DESCRIPTION</h2>
<p>Validate that a module is correct.</p>
<p>This command provides deep validation of a module's content, including errors, warnings, and linter-like advice. Checks are run not only on the initial module, but it's transitively loaded dependencies.</p>
<p>By default the command only shows diagnostics with severity `bug` and `error`, but `warning`, `notes`, and `help` can be output with the `--level` argument. This argument also takes the values `none` and `all`.</p>
<p>```text ??? sdml validate <b>--level</b> all <b>-i</b> examples/errors/i0506.sdm note[I0506]: identifier not using preferred casing ?????? examples/errors/i0506.sdm:1:8 ??? 1 ??? module Example &lt;https://example.com/api&gt; is ??? ^^^^^^^ this identifier ??? = expected snake case (snake_case) = help: for more details, see &lt;https://sdml.io/errors/#I0506&gt;</p>
<p>note[I0506]: identifier not using preferred casing ?????? examples/errors/i0506.sdm:3:13 ??? 3 ??? structure access_record is ??? ^^^^^^^^^^^^^ this identifier ??? = expected upper camel case (UpperCamelCase) = help: for more details, see &lt;https://sdml.io/errors/#I0506&gt; ```</p>
<p>The `check-constraints` option turns on (it's default is off) the checking of constraints for correctness.</p>
<p>Additionally, a `short-form` option will generate diagnostics using a CSV format that is easier for tools to parse. The fields in this format are: severity, file name, start line, start column, end line, end column, error code, and message.</p>
<p>```text ??? sdml validate <b>--level</b> all <b>--short-form</b> <b>-i</b> examples/errors/i0506.sdm note,examples/errors/i0506.sdm,1,8,1,15,I0506,identifier not using preferred casing note,examples/errors/i0506.sdm,3,13,3,26,I0506,identifier not using preferred casing ```</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[MODULE]</dd> 
 
<dd>SDML module, loaded using the standard resolver</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--level</b> &lt;LEVEL&gt;</p>
<dl> 
 
<dd>Possible values: - none: Turn off reporting - bugs: Implementation bugs - errors: Module errors - warnings: Module warnings - notes: Module informational notes - help: Style and other help - all: Turn it all on[default: warnings]</dd>
</dl>
<p><b>-c</b>, <b>--check-constraints</b></p>
<dl> 
 
<dd>Enable the checking of constraints in the model</dd>
</dl>
<p><b>-s</b>, <b>--short-form</b></p>
<dl> 
 
<dd>Enable the short form (CSV) output</dd>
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
