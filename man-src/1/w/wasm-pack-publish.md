---
title: "wasm-pack-publish(1)"
name: "wasm-pack-publish"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-pack-publish/"
description: "wasm-pack publish – ???? pack up your npm package and publish!"
---

<p>wasm-pack publish – ???? pack up your npm package and publish!</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-pack publish [OPTIONS] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>???? pack up your npm package and publish!</p> <h3>Arguments:</h3>
<dl> 
<dt>[PATH]</dt> 
<dd>The path to the Rust crate. If not set, searches up the path from the current directory</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--target</b> &lt;TARGET&gt;</dt> 
<dd>Sets the target environment. [possible values: bundler, nodejs, web, no-modules] [default: bundler]</dd> 
<dt><b>-a</b>, <b>--access</b> &lt;ACCESS&gt;</dt> 
<dd>The access level for the package to be published</dd> 
<dt><b>--tag</b> &lt;TAG&gt;</dt> 
<dd>The distribution tag being used for publishing. See https://docs.npmjs.com/cli/dist-tag</dd> 
<dt><b>-d</b>, <b>--pkg-dir</b> &lt;PKG_DIRECTORY&gt;</dt> 
<dd>The name of the output directory where the npm package is stored [default: pkg]</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
