---
title: "eslint(1)"
name: "eslint"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eslint/"
description: "eslint – JavaScript"
---

<p>eslint – JavaScript</p> <h2>DESCRIPTION</h2>
<p>eslint [options] file.js [file.js] [dir]</p> <h3>Basic configuration:</h3>
<dl> 
<dt><b>--no-eslintrc</b></dt> 
<dd>Disable use of configuration from .eslintrc.*</dd> 
<dt><b>-c</b>, <b>--config</b> path::String</dt> 
<dd>Use this configuration, overriding .eslintrc.* config options if present</dd> 
<dt><b>--env</b> [String]</dt> 
<dd>Specify environments</dd> 
<dt><b>--ext</b> [String]</dt> 
<dd>Specify JavaScript file extensions - default: .js</dd> 
<dt><b>--global</b> [String]</dt> 
<dd>Define global variables</dd> 
<dt><b>--parser</b> String</dt> 
<dd>Specify the parser to be used</dd> 
<dt><b>--parser-options</b> Object</dt> 
<dd>Specify parser options</dd> 
<dt><b>--resolve-plugins-relative-to</b> path::String</dt> 
<dd>A folder where plugins should be resolved from, CWD by default</dd>
</dl> <h3>Specifying rules and plugins:</h3>
<dl> 
<dt><b>--rulesdir</b> [path::String]</dt> 
<dd>Use additional rules from this directory</dd> 
<dt><b>--plugin</b> [String]</dt> 
<dd>Specify plugins</dd> 
<dt><b>--rule</b> Object</dt> 
<dd>Specify rules</dd>
</dl> <h3>Fixing problems:</h3>
<dl> 
<dt><b>--fix</b></dt> 
<dd>Automatically fix problems</dd> 
<dt><b>--fix-dry-run</b></dt> 
<dd>Automatically fix problems without saving the changes to the file system</dd> 
<dt><b>--fix-type</b> Array</dt> 
<dd>Specify the types of fixes to apply (problem, suggestion, layout)</dd>
</dl> <h3>Ignoring files:</h3>
<dl> 
<dt><b>--ignore-path</b> path::String</dt> 
<dd>Specify path of ignore file</dd> 
<dt><b>--no-ignore</b></dt> 
<dd>Disable use of ignore files and patterns</dd> 
<dt><b>--ignore-pattern</b> [String]</dt> 
<dd>Pattern of files to ignore (in addition to those in .eslintignore)</dd>
</dl> <h3>Using stdin:</h3>
<dl> 
<dt><b>--stdin</b></dt> 
<dd>Lint code provided on &lt;STDIN&gt; - default: false</dd> 
<dt><b>--stdin-filename</b> String</dt> 
<dd>Specify filename to process STDIN as</dd>
</dl> <h3>Handling warnings:</h3>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Report errors only - default: false</dd> 
<dt><b>--max-warnings</b> Int</dt> 
<dd>Number of warnings to trigger nonzero exit code - default: <b>-1</b></dd>
</dl> <h3>Output:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b> path::String</dt> 
<dd>Specify file to write report to</dd> 
<dt><b>-f</b>, <b>--format</b> String</dt> 
<dd>Use a specific output format - default: stylish</dd> 
<dt><b>--color</b>, <b>--no-color</b></dt> 
<dd>Force enabling/disabling of color</dd>
</dl> <h3>Inline configuration comments:</h3>
<dl> 
<dt><b>--no-inline-config</b></dt> 
<dd>Prevent comments from changing config or rules</dd> 
<dt><b>--report-unused-disable-directives</b></dt> 
<dd>Adds reported errors for unused eslint-disable directives</dd>
</dl> <h3>Caching:</h3>
<dl> 
<dt><b>--cache</b></dt> 
<dd>Only check changed files - default: false</dd> 
<dt><b>--cache-file</b> path::String</dt> 
<dd>Path to the cache file. Deprecated: use <b>--cache-location</b> - default: .eslintcache</dd> 
<dt><b>--cache-location</b> path::String</dt> 
<dd>Path to the cache file or directory</dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>--init</b></dt> 
<dd>Run config initialization wizard - default: false</dd> 
<dt><b>--debug</b></dt> 
<dd>Output debugging information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output the version number</dd> 
<dt><b>--print-config</b> path::String</dt> 
<dd>Print the configuration for the given file</dd>
</dl>
