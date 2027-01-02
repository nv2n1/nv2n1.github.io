---
title: "drt-tools(1)"
name: "drt-tools"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools/"
description: "drt-tools"
---

<p>drt-tools</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools [--force-download] [-f|--force] [-n ] [-v|--verbose]... [-q|--quiet]... [--mirror] [--buildd] [-h|--help] &lt;subcommands&gt;</code></pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force-download</b></dt> 
<dd>Force download of files <p>If this option is set, all files will be fetched from mirrors, UDD, etc.</p> </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force processing</dd> 
<dt><b>-n</b></dt> 
<dd>Only print actions to perform without running any commands <p>This option is especially useful if one wants to produce a list of `wb` commands where the output is copied to the `buildd` server and directly executed there.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>--mirror</b> <i>&lt;MIRROR&gt;</i> [default: https://deb.debian.org/debian]</dt> 
<dd>Archive mirror <p>Information on packages, sources and releases is downloaded from this mirror.</p> </dd> 
<dt><b>--buildd</b> <i>&lt;BUILDD&gt;</i> [default: wuiet.debian.org]</dt> 
<dd>`buildd` server <p>To schedule `wanna-build` actions, a SSH connection is established to this server.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>drt-tools-process-excuses(1)</dt> 
<dd>Process current excuses.yaml and prepare a list of binNMUs required for testing migration and list of unblocks</dd> 
<dt>drt-tools-nmu-transition(1)</dt> 
<dd>Prepare and schedule binNMUs for a transition</dd> 
<dt>drt-tools-nmu-buildinfo(1)</dt> 
<dd>Prepare binNMUs based on a list of buildinfo files</dd> 
<dt>drt-tools-grep-excuses(1)</dt> 
<dd>Grep excuses for a list of packages and/or maintainers</dd> 
<dt>drt-tools-nmu-eso(1)</dt> 
<dd>Prepare binNMUs to rebuild for outdated Built-Using</dd> 
<dt>drt-tools-nmu-version-skew(1)</dt> 
<dd>Prepare rebuilds for version skew in Multi-Arch: same packages</dd> 
<dt>drt-tools-nmu-list(1)</dt> 
<dd>BinNMU a list of packages</dd>
</dl>
