---
title: "esbuild-wasm(1)"
name: "esbuild-wasm"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esbuild-wasm/"
description: "esbuild – an extremely fast JavaScript bundler and minifier"
---

<p>esbuild – an extremely fast JavaScript bundler and minifier</p> <h2>SYNOPSIS</h2>
<pre><code>esbuild [options] [entry points]</code></pre><h2>DESCRIPTION</h2>
<p><b>esbuild</b> is a JavaScript bundler and minifier. It packages up JavaScript and TypeScript code for distribution on the web.</p>
<p>Why build another JavaScript build tool? The current build tools for the web are at least an order of magnitude slower than they should be. It is hoped that this project serves as an “existence proof” that JavaScript tooling can be much, much faster.</p> <h2>SIMPLE OPTIONS</h2>
<dl> 
<dt><b>--bundle</b></dt> 
<dd>Bundle all dependencies into the output files</dd> 
<dt><b>--define:</b><i>K</i><b>=</b><i>V</i></dt> 
<dd>Substitute <i>K</i> with <i>V</i> while parsing</dd> 
<dt><b>--external:</b><i>M</i></dt> 
<dd>Exclude module <i>M</i> from the bundle (can use * wildcards)</dd> 
<dt><b>--format=</b><i>...</i></dt> 
<dd>Output format (iife | cjs | esm, no default when not bundling, otherwise default is iife when platform is browser and cjs when platform is node)</dd> 
<dt><b>--loader:</b><i>X</i><b>=</b><i>L</i></dt> 
<dd>Use loader <i>L</i> to load file extension <i>X</i>, where <i>L</i> is one of: base64 | binary | copy | css | dataurl | empty | file | global-css | js | json | jsx | local-css | text | ts | tsx</dd> 
<dt><b>--minify</b></dt> 
<dd>Minify the output (sets all --minify-* flags)</dd> 
<dt><b>--outdir=</b><i>...</i></dt> 
<dd>The output directory (for multiple entry points)</dd> 
<dt><b>--outfile=</b><i>...</i></dt> 
<dd>The output file (for one entry point)</dd> 
<dt><b>--packages=</b><i>...</i></dt> 
<dd>Set to “external” to avoid bundling any package</dd> 
<dt><b>--platform=</b><i>...</i></dt> 
<dd>Platform target (browser | node | neutral, default browser)</dd> 
<dt><b>--serve=</b><i>...</i></dt> 
<dd>Start a local HTTP server on this host:port for outputs</dd> 
<dt><b>--sourcemap</b></dt> 
<dd>Emit a source map</dd> 
<dt><b>--splitting</b></dt> 
<dd>Enable code splitting (currently only for esm)</dd> 
<dt><b>--target=</b><i>...</i></dt> 
<dd>Environment target (e.g. es2017, chrome58, firefox57, safari11, edge16, node10, ie9, opera45, default esnext)</dd> 
<dt><b>--watch</b></dt> 
<dd>Watch mode: rebuild on file system changes (stops when stdin is closed, use “--watch=forever” to ignore stdin)</dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt><b>--allow-overwrite</b></dt> 
<dd>Allow output files to overwrite input files</dd> 
<dt><b>--analyze</b></dt> 
<dd>Print a report about the contents of the bundle (use “--analyze=verbose” for a detailed report)</dd> 
<dt><b>--asset-names=</b><i>...</i></dt> 
<dd>Path template to use for “file” loader files (default “[name]-[hash]”)</dd> 
<dt><b>--banner:</b><i>T</i><b>=</b><i>...</i></dt> 
<dd>Text to be prepended to each output file of type T where T is one of: css | js</dd> 
<dt><b>--certfile=</b><i>...</i></dt> 
<dd>Certificate for serving HTTPS (see also “--keyfile”)</dd> 
<dt><b>--charset=utf8</b></dt> 
<dd>Do not escape UTF-8 code points</dd> 
<dt><b>--chunk-names=</b><i>...</i></dt> 
<dd>Path template to use for code splitting chunks (default “[name]-[hash]”)</dd> 
<dt><b>--color=</b><i>...</i></dt> 
<dd>Force use of color terminal escapes (true | false)</dd> 
<dt><b>--drop:</b><i>...</i></dt> 
<dd>Remove certain constructs (console | debugger)</dd> 
<dt><b>--drop-labels=</b><i>...</i></dt> 
<dd>Remove labeled statements with these label names</dd> 
<dt><b>--entry-names=</b><i>...</i></dt> 
<dd>Path template to use for entry point output paths (default “[dir]/[name]”, can also use “[hash]”)</dd> 
<dt><b>--footer:</b><i>T</i><b>=</b><i>...</i></dt> 
<dd>Text to be appended to each output file of type T where T is one of: css | js</dd> 
<dt><b>--global-name=</b><i>...</i></dt> 
<dd>The name of the global for the IIFE format <b>--ignore-annotations</b> Enable this to work with packages that have incorrect tree-shaking annotations</dd> 
<dt><b>--inject:</b><i>F</i></dt> 
<dd>Import the file <i>F</i> into all input files and automatically replace matching globals with imports</dd> 
<dt><b>--jsx-dev</b></dt> 
<dd>Use React’s automatic runtime in development mode</dd> 
<dt><b>--jsx-factory=</b><i>...</i></dt> 
<dd>What to use for JSX instead of React.createElement</dd> 
<dt><b>--jsx-fragment=</b><i>...</i></dt> 
<dd>What to use for JSX instead of React.Fragment</dd> 
<dt><b>--jsx-import-source=</b><i>...</i></dt> 
<dd>Override the package name for the automatic runtime (default “react”)</dd> 
<dt><b>--jsx-side-effects</b></dt> 
<dd>Do not remove unused JSX expressions</dd> 
<dt><b>--jsx=</b><i>...</i></dt> 
<dd>Set to “automatic” to use React’s automatic runtime or to “preserve” to disable transforming JSX to JS</dd> 
<dt><b>--keep-names</b></dt> 
<dd>Preserve “name” on functions and classes</dd> 
<dt><b>--keyfile=</b><i>...</i></dt> 
<dd>Key for serving HTTPS (see also “--certfile”)</dd> 
<dt><b>--legal-comments=</b><i>...</i></dt> 
<dd>Where to place legal comments (none | inline | eof | linked | external, default eof when bundling and inline otherwise)</dd> 
<dt><b>--line-limit=</b><i>...</i></dt> 
<dd>Lines longer than this will be wrap onto a new line</dd> 
<dt><b>--log-level=</b><i>...</i></dt> 
<dd>Disable logging (verbose | debug | info | warning | error | silent, default info)</dd> 
<dt><b>--log-limit=</b><i>...</i></dt> 
<dd>Maximum message count or 0 to disable (default 6)</dd> 
<dt><b>--log-override:</b><i>X</i><b>=</b><i>Y</i></dt> 
<dd>Use log level <i>Y</i> for log messages with identifier <i>X</i></dd> 
<dt><b>--main-fields=</b><i>...</i></dt> 
<dd>Override the main file order in package.json (default “browser,module,main” when platform is browser and “main,module” when platform is node)</dd> 
<dt><b>--mangle-cache=</b><i>...</i></dt> 
<dd>Save “mangle props” decisions to a JSON file</dd> 
<dt><b>--mangle-props=</b><i>...</i></dt> 
<dd>Rename all properties matching a regular expression</dd> 
<dt><b>--mangle-quoted=</b><i>...</i></dt> 
<dd>Enable renaming of quoted properties (true | false)</dd> 
<dt><b>--metafile=</b><i>...</i></dt> 
<dd>Write metadata about the build to a JSON file (see also: https://esbuild.github.io/analyze/)</dd> 
<dt><b>--minify-whitespace</b></dt> 
<dd>Remove whitespace in output files</dd> 
<dt><b>--minify-identifiers</b></dt> 
<dd>Shorten identifiers in output files</dd> 
<dt><b>--minify-syntax</b></dt> 
<dd>Use equivalent but shorter syntax in output files</dd> 
<dt><b>--out-extension:</b><i>.js</i><b>=</b><i>.mjs</i></dt> 
<dd>Use a custom output extension instead of “.js”</dd> 
<dt><b>--outbase=</b><i>...</i></dt> 
<dd>The base path used to determine entry point output paths (for multiple entry points)</dd> 
<dt><b>--preserve-symlinks</b></dt> 
<dd>Disable symlink resolution for module lookup</dd> 
<dt><b>--public-path=</b><i>...</i></dt> 
<dd>Set the base URL for the “file” loader</dd> 
<dt><b>--pure:</b><i>N</i></dt> 
<dd>Mark the name <i>N</i> as a pure function for tree shaking</dd> 
<dt><b>--reserve-props=</b><i>...</i></dt> 
<dd>Do not mangle these properties</dd> 
<dt><b>--resolve-extensions=</b><i>...</i></dt> 
<dd>A comma-separated list of implicit extensions (default “.tsx,.ts,.jsx,.js,.css,.json”)</dd> 
<dt><b>--serve-fallback</b><i>...</i></dt> 
<dd>Serve this HTML page when the request doesn’t match</dd> 
<dt><b>--servedir=</b><i>...</i></dt> 
<dd>What to serve in addition to generated output files</dd> 
<dt><b>--source-root=</b><i>...</i></dt> 
<dd>Sets the “sourceRoot” field in generated source maps</dd> 
<dt><b>--sourcefile=</b><i>...</i></dt> 
<dd>Set the source file for the source map (for stdin)</dd> 
<dt><b>--sourcemap=external</b></dt> 
<dd>Do not link to the source map with a comment</dd> 
<dt><b>--sourcemap=inline</b></dt> 
<dd>Emit the source map with an inline data URL</dd> 
<dt><b>--sources-content=false</b></dt> 
<dd>Omit “sourcesContent” in generated source maps</dd> 
<dt><b>--supported:</b><i>F</i><b>=</b><i>...</i></dt> 
<dd>Consider syntax <i>F</i> to be supported (true | false)</dd> 
<dt><b>--tree-shaking=</b><i>...</i></dt> 
<dd>Force tree shaking on or off (false | true)</dd> 
<dt><b>--tsconfig=</b><i>...</i></dt> 
<dd>Use this tsconfig.json file instead of other ones</dd> 
<dt><b>--tsconfig-raw=</b><i>...</i></dt> 
<dd>Override all tsconfig.json files with this string</dd> 
<dt><b>--version</b></dt> 
<dd>Print the current version (0.25.0) and exit</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>esbuild --bundle entry_point.js --outdir=dist --minify --sourcemap</b></dt> 
<dd># Produces dist/entry_point.js and dist/entry_point.js.map</dd> 
<dt><b>esbuild --bundle entry_point.js --outfile=out.js --loader:.js=jsx</b></dt> 
<dd># Allow JSX syntax in .js files</dd> 
<dt><b>esbuild example.js --outfile=out.js --define:RELEASE=true</b></dt> 
<dd># Substitute the identifier RELEASE for the literal true</dd> 
<dt><b>esbuild --minify --loader=ts &lt; input.ts &gt; output.js</b></dt> 
<dd># Provide input via stdin, get output via stdout</dd> 
<dt><b>esbuild app.ts --bundle --watch</b></dt> 
<dd># Automatically rebuild when input files are changed</dd> 
<dt><b>esbuild app.ts --bundle --servedir=www --outdir=www/js</b></dt> 
<dd># Start a local HTTP server for everything in “www”</dd>
</dl> <h2>AUTHOR</h2>
<p>esbuild is written by Evan Wallace.</p>
<p>This manual page is prepared for Debian by Anthony Fok using information from upstream README.md and output of <b>esbuild --help</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Evan Wallace <br/> License: MIT (Expat)</p> <h2>SEE ALSO</h2>
<p>Documentation: <b>https://esbuild.github.io/</b></p>
<p>Repository: <b>https://github.com/evanw/esbuild</b></p>
