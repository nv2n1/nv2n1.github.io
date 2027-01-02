---
title: "ts-node-transpile-only(1)"
name: "ts-node-transpile-only"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts-node-transpile-only/"
description: "ts-node-transpile-only – execute JavaScript and TypeScript code"
---

<p>ts-node-transpile-only – execute JavaScript and TypeScript code</p> <h2>SYNOPSIS</h2>
<pre><code>ts-node-transpile-only [options] [-e script] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Runs the given script, either in a file or inlined with the <b>-e</b> switch, using Node.js or TypeScript. It is equivalent to running ts-node with the <b>--transpile-only</b> switch.</p>
<dl> 
<dt><b>-e</b>, <b>--eval</b> [code]</dt> 
<dd>Evaluate code</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print result of `--eval`</dd> 
<dt><b>-r</b>, <b>--require</b> [path]</dt> 
<dd>Require a node module before execution</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Opens the REPL even if stdin does not appear to be a terminal</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print CLI usage</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print module version information</dd> 
<dt><b>-s</b>, <b>--script-mode</b></dt> 
<dd>Use cwd from &lt;script.ts&gt; instead of current directory</dd> 
<dt><b>-T</b>, <b>--transpile-only</b></dt> 
<dd>Use TypeScript's faster `transpileModule`</dd> 
<dt><b>-H</b>, <b>--compiler-host</b></dt> 
<dd>Use TypeScript's compiler host API</dd> 
<dt><b>-I</b>, <b>--ignore</b> [pattern]</dt> 
<dd>Override the path patterns to skip compilation</dd> 
<dt><b>-P</b>, <b>--project</b> [path]</dt> 
<dd>Path to TypeScript JSON project file</dd> 
<dt><b>-C</b>, <b>--compiler</b> [name]</dt> 
<dd>Specify a custom TypeScript compiler</dd>
</dl>
<p><b>-D</b>, <b>--ignore-diagnostics</b> [code] Ignore TypeScript warnings by diagnostic code</p>
<dl> 
<dt><b>-O</b>, <b>--compiler-options</b> [opts]</dt> 
<dd>JSON object to merge with compiler options</dd> 
<dt><b>--dir</b></dt> 
<dd>Specify working directory for config resolution</dd> 
<dt><b>--scope</b></dt> 
<dd>Scope compiler to files within `cwd` only</dd> 
<dt><b>--files</b></dt> 
<dd>Load `files`, `include` and `exclude` from `tsconfig.json` on startup</dd> 
<dt><b>--pretty</b></dt> 
<dd>Use pretty diagnostic formatter (usually enabled by default)</dd> 
<dt><b>--skip-project</b></dt> 
<dd>Skip reading `tsconfig.json`</dd> 
<dt><b>--skip-ignore</b></dt> 
<dd>Skip `--ignore` checks</dd> 
<dt><b>--prefer-ts-exts</b></dt> 
<dd>Prefer importing TypeScript files over JavaScript files</dd> 
<dt><b>--log-error</b></dt> 
<dd>Logs TypeScript errors to stderr instead of throwing exceptions</dd>
</dl>
