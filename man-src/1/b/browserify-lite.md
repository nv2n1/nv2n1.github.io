---
title: "browserify-lite(1)"
name: "browserify-lite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-browserify-lite/"
description: "browserify-lite – bundle javascript file"
---

<p>browserify-lite – bundle javascript file</p> <h2>SYNOPSIS</h2>
<pre><code>browserify-lite ./entry-file.js --outfile bundle.js</code></pre><h2>DESCRIPTION</h2>
<p>Browserify-lite is a tool that allows developers to write Node.js-style modules that compile for use in the browser.</p>
<p>This tool is a lite version a browserify:</p> <ul> <li>No builtin Node.js shims.</li> <li>Naive AST tokenization for require instead of true AST parsing. All require statements are found regardless of if they are in an `if` statement or a function body that is never called.</li> <li>Only supports a single entry file and the <b>--outfile</b> parameter, nothing else.</li> <li>No source maps.</li> <li>Minimal dependencies.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>--outfile</b></dt> 
<dd>Write the browserify bundle to this file</dd> 
<dt><b>--standalone</b> xyz</dt> 
<dd>Export as window.xyz</dd> 
<dt><b>--help</b></dt> 
<dd>Help screen</dd>
</dl> <h2>SEE ALSO</h2>
<p>browserify(1)</p>
