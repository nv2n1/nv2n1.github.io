---
title: "babeljs(1)"
name: "babeljs"
section: "1"
letter: "b"
url: "/docs/linux/man/1-babeljs/"
description: "babel.js – The compiler for writing next generation JavaScript"
---

<p>babel.js – The compiler for writing next generation JavaScript</p> <h2>SYNOPSIS</h2>
<pre><code>babel [options] &lt;files ...&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--filename</b> [filename]</dt> 
<dd>The filename to use when reading from stdin. This will be used in source-maps, errors etc.</dd> 
<dt><b>--presets</b> [list]</dt> 
<dd>A comma-separated list of preset names.</dd> 
<dt><b>--plugins</b> [list]</dt> 
<dd>A comma-separated list of plugin names.</dd> 
<dt><b>--config-file</b> [path]</dt> 
<dd>Path to a .babelrc file to use.</dd> 
<dt><b>--env-name</b> [name]</dt> 
<dd>The name of the 'env' to use when loading configs and plugins. Defaults to the value of BABEL_ENV, or else NODE_ENV, or else 'development'.</dd> 
<dt><b>--root-mode</b> [mode]</dt> 
<dd>The project-root resolution mode. One of 'root' (the default), 'upward', or 'upward-optional'.</dd>
</dl>
<p><b>--source-type</b> [script|module]</p>
<dl> 
<dt><b>--no-babelrc</b></dt> 
<dd>Whether or not to look up .babelrc and .babelignore files.</dd> 
<dt><b>--ignore</b> [list]</dt> 
<dd>List of glob paths to **not** compile.</dd> 
<dt><b>--only</b> [list]</dt> 
<dd>List of glob paths to **only** compile.</dd> 
<dt><b>--no-highlight-code</b></dt> 
<dd>Enable or disable ANSI syntax highlighting of code frames. (on by default)</dd> 
<dt><b>--no-comments</b></dt> 
<dd>Write comments to generated output. (true by default)</dd> 
<dt><b>--retain-lines</b></dt> 
<dd>Retain line numbers. This will result in really ugly code.</dd> 
<dt><b>--compact</b> [true|false|auto]</dt> 
<dd>Do not include superfluous whitespace characters and line terminators.</dd> 
<dt><b>--minified</b></dt> 
<dd>Save as many bytes when printing. (false by default)</dd> 
<dt><b>--auxiliary-comment-before</b> [string]</dt> 
<dd>Print a comment before any injected non-user code.</dd> 
<dt><b>--auxiliary-comment-after</b> [string]</dt> 
<dd>Print a comment after any injected non-user code.</dd>
</dl>
<p><b>-s</b>, <b>--source-maps</b> [true|false|inline|both]</p>
<dl> 
<dt><b>--source-map-target</b> [string]</dt> 
<dd>Set `file` on returned source map.</dd> 
<dt><b>--source-file-name</b> [string]</dt> 
<dd>Set `sources[0]` on returned source map.</dd> 
<dt><b>--source-root</b> [filename]</dt> 
<dd>The root from which all sources are relative.</dd> 
<dt><b>--module-root</b> [filename]</dt> 
<dd>Optional prefix for the AMD module formatter that will be prepended to the filename on module definitions.</dd> 
<dt><b>-M</b>, <b>--module-ids</b></dt> 
<dd>Insert an explicit id for modules.</dd> 
<dt><b>--module-id</b> [string]</dt> 
<dd>Specify a custom name for module ids.</dd> 
<dt><b>-x</b>, <b>--extensions</b> [extensions]</dt> 
<dd>List of extensions to compile when a directory has been the input. [.js,.jsx,.es6,.es,.mjs,.cjs]</dd> 
<dt><b>--keep-file-extension</b></dt> 
<dd>Preserve the file extensions of the input files.</dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Recompile files on changes.</dd> 
<dt><b>--skip-initial-build</b></dt> 
<dd>Do not compile files before watching.</dd> 
<dt><b>-o</b>, <b>--out-file</b> [out]</dt> 
<dd>Compile all input files into a single file.</dd> 
<dt><b>-d</b>, <b>--out-dir</b> [out]</dt> 
<dd>Compile an input directory of modules into an output directory.</dd> 
<dt><b>--relative</b></dt> 
<dd>Compile into an output directory relative to input directory or file. Requires <b>--out-dir</b> [out]</dd> 
<dt><b>-D</b>, <b>--copy-files</b></dt> 
<dd>When compiling a directory copy over non-compilable files.</dd> 
<dt><b>--include-dotfiles</b></dt> 
<dd>Include dotfiles when compiling and copying non-compilable files.</dd> 
<dt><b>--no-copy-ignored</b></dt> 
<dd>Exclude ignored files when copying non-compilable files.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Log everything. This option conflicts with <b>--quiet</b></dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't log anything. This option conflicts with <b>--verbose</b></dd> 
<dt><b>--delete-dir-on-start</b></dt> 
<dd>Delete the out directory before compilation.</dd> 
<dt><b>--out-file-extension</b> [string]</dt> 
<dd>Use a specific extension for the output files</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output the version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help for command</dd>
</dl>
