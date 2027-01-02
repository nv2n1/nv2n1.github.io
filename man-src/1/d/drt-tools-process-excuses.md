---
title: "drt-tools-process-excuses(1)"
name: "drt-tools-process-excuses"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-process-excuses/"
description: "drt-tools-process-excuses – Process current excuses.yaml and prepare a list of binNMUs required for testing migration and list of unblocks"
---

<p>drt-tools-process-excuses – Process current excuses.yaml and prepare a list of binNMUs required for testing migration and list of unblocks</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools process-excuses [--ignore-age] [--ignore-autopkgtests] [-v|--verbose]... [-q|--quiet]... [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Process current excuses.yaml and prepare a list of binNMUs required for testing migration and list of unblocks</p>
<p>For unblocks, this command parses the current excuses and prepares a list of packages in testing-proposed-updates and packages that have been rebuilt in unstable but are blocked by the freeze.</p>
<p>For rebuilds, the command checks for packages that could migrate to testing if all binaries would have been built on a `buildd`. Packages are only consider if all other checks pass (e.g., `piuparts` and `autopkgtests`) that also have reached half of the required age are considered.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ignore-age</b></dt> 
<dd>Ignore age of packages</dd> 
<dt><b>--ignore-autopkgtests</b></dt> 
<dd>Ignore results from autopkgtests</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
