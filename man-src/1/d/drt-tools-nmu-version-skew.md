---
title: "drt-tools-nmu-version-skew(1)"
name: "drt-tools-nmu-version-skew"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-nmu-version-skew/"
description: "drt-tools-nmu-version-skew – Prepare rebuilds for version skew in Multi-Arch: same packages"
---

<p>drt-tools-nmu-version-skew – Prepare rebuilds for version skew in Multi-Arch: same packages</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools nmu-version-skew [--bp] [-s|--suite] [-v|--verbose]... [-q|--quiet]... [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Prepare rebuilds for version skew in Multi-Arch: same packages</p>
<p>Packages producing MA: same binary packages are required to have the same binNMU version number across all architectures. This command checks the archive for packages where this constraint is currently not met and produces a list of binNMUs to sync the binNMU versions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bp</b> <i>&lt;BUILD_PRIORITY&gt;</i> [default: -50]</dt> 
<dd>Build priority <p>If specified, the binNMUs are scheduled with the given build priority. Builds with a positive priority will be built earlier.</p> </dd> 
<dt><b>-s</b>, <b>--suite</b> <i>&lt;SUITE&gt;</i> [default: unstable]</dt> 
<dd>Suite for binNMUs</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
