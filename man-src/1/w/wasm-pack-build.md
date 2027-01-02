---
title: "wasm-pack-build(1)"
name: "wasm-pack-build"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-pack-build/"
description: "wasm-pack build – ??????? build your npm package!"
---

<p>wasm-pack build – ??????? build your npm package!</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-pack build [OPTIONS] [PATH] [EXTRA_OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>??????? build your npm package!</p> <h3>Arguments:</h3>
<dl> 
<dt>[PATH]</dt> 
<dd>The path to the Rust crate. If not set, searches up the path from the current directory</dd> 
<dt>[EXTRA_OPTIONS]...</dt> 
<dd>List of extra options to pass to `cargo build`</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--scope</b> &lt;SCOPE&gt;</dt> 
<dd>The npm scope to use in package.json, if any</dd> 
<dt><b>-m</b>, <b>--mode</b> &lt;MODE&gt;</dt> 
<dd>Sets steps to be run. [possible values: no-install, normal, force] [default: normal]</dd> 
<dt><b>--no-typescript</b></dt> 
<dd>By default a *.d.ts file is generated for the generated JS file, but this flag will disable generating this TypeScript file</dd> 
<dt><b>--weak-refs</b></dt> 
<dd>Enable usage of the JS weak references proposal</dd> 
<dt><b>--reference-types</b></dt> 
<dd>Enable usage of WebAssembly reference types</dd> 
<dt><b>-t</b>, <b>--target</b> &lt;TARGET&gt;</dt> 
<dd>Sets the target environment. [possible values: bundler, nodejs, web, no-modules, deno] [default: bundler]</dd> 
<dt><b>--debug</b></dt> 
<dd>Deprecated. Renamed to `--dev`</dd> 
<dt><b>--dev</b></dt> 
<dd>Create a development build. Enable debug info, and disable optimizations</dd> 
<dt><b>--release</b></dt> 
<dd>Create a release build. Enable optimizations and disable debug info</dd> 
<dt><b>--profiling</b></dt> 
<dd>Create a profiling build. Enable optimizations and debug info</dd> 
<dt><b>--profile</b> &lt;PROFILE&gt;</dt> 
<dd>User-defined profile with <b>--profile</b> flag</dd> 
<dt><b>-d</b>, <b>--out-dir</b> &lt;OUT_DIR&gt;</dt> 
<dd>Sets the output directory with a relative path [default: pkg]</dd> 
<dt><b>--out-name</b> &lt;OUT_NAME&gt;</dt> 
<dd>Sets the output file names. Defaults to package name</dd> 
<dt><b>--no-pack</b></dt> 
<dd>Option to not generate a package.json</dd> 
<dt><b>--no-opt</b></dt> 
<dd>Option to skip optimization with wasm-opt</dd> 
<dt><b>--panic-unwind</b></dt> 
<dd>Build with panic=unwind. Requires the nightly Rust toolchain; uses `-Z build-std` to rebuild `std` with `-Cpanic=unwind` so panics can be caught at FFI boundaries instead of aborting the WebAssembly instance. The nightly toolchain, `rust-src` component, and nightly `wasm32-unknown-unknown` target will be installed via `rustup` if not already present</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
