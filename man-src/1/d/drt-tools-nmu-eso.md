---
title: "drt-tools-nmu-eso(1)"
name: "drt-tools-nmu-eso"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-nmu-eso/"
description: "drt-tools-nmu-eso – Prepare binNMUs to rebuild for outdated Built-Using"
---

<p>drt-tools-nmu-eso – Prepare binNMUs to rebuild for outdated Built-Using</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools nmu-eso [--bp] [-s|--suite] [--field] [-v|--verbose]... [-q|--quiet]... [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Prepare binNMUs to rebuild for outdated Built-Using</p>
<p>Collect a list of all packages that refer to `Extra-Source-Only: yes` source packages in their `Built-Using` field. The command also support to check packages where `Static-Built-Using` or `X-Cargo-Built-Using` refers to packages no longer in the archive. The latter is useful to check for rebuilds of Rust and Go packages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bp</b> <i>&lt;BUILD_PRIORITY&gt;</i> [default: -50]</dt> 
<dd>Build priority <p>If specified, the binNMUs are scheduled with the given build priority. Builds with a positive priority will be built earlier.</p> </dd> 
<dt><b>-s</b>, <b>--suite</b> <i>&lt;SUITE&gt;</i> [default: unstable]</dt> 
<dd>Suite for binNMUs</dd> 
<dt><b>--field</b> <i>&lt;FIELD&gt;</i></dt> 
<dd>Select the binary package field to check for outdated information <p>By default, the `Built-Using` field is checked. Other supported values are `Static-Built-Using` and `X-Cargo-Built-Using`. This option can be specfied multiple times to check several fields at the same time.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
