---
title: "babeljs-7-node(1)"
name: "babeljs-7-node"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeljs-7-node/"
description: "babel-node.js – CLI that works exactly the same as the Node.js CLI, with the added benefit of compiling with Babel presets and plugins before running it"
---

<p>babel-node.js – CLI that works exactly the same as the Node.js CLI, with the added benefit of compiling with Babel presets and plugins before running it</p> <h2>SYNOPSIS</h2>
<pre><code>babel-node [options] [ -e script | script.js ] [arguments]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--eval</b> [script]</dt> 
<dd>Evaluate script</dd> 
<dt><b>--no-babelrc</b></dt> 
<dd>Specify whether or not to use .babelrc and .babelignore files</dd> 
<dt><b>-r</b>, <b>--require</b> [module]</dt> 
<dd>Require module</dd> 
<dt><b>-p</b>, <b>--print</b> [code]</dt> 
<dd>Evaluate script and print result</dd> 
<dt><b>-o</b>, <b>--only</b> [globs]</dt> 
<dd>A comma-separated list of glob patterns to compile</dd> 
<dt><b>-i</b>, <b>--ignore</b> [globs]</dt> 
<dd>A comma-separated list of glob patterns to skip compiling</dd> 
<dt><b>-x</b>, <b>--extensions</b> [extensions]</dt> 
<dd>List of extensions to hook into [.es6,.js,.es,.jsx,.mjs]</dd> 
<dt><b>--config-file</b> [path]</dt> 
<dd>Path to the babel config file to use. Defaults to working directory babel.config.js</dd> 
<dt><b>--env-name</b> [name]</dt> 
<dd>The name of the 'env' to use when loading configs and plugins. Defaults to the value of BABEL_ENV, or else NODE_ENV, or else 'development'.</dd> 
<dt><b>--root-mode</b> [mode]</dt> 
<dd>The project-root resolution mode. One of 'root' (the default), 'upward', or 'upward-optional'.</dd>
</dl>
<p><b>-w</b>, <b>--plugins</b> [string]</p>
<p><b>-b</b>, <b>--presets</b> [string]</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output the version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help for command</dd>
</dl>
