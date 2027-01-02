---
title: "drt-tools-nmu-list(1)"
name: "drt-tools-nmu-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-nmu-list/"
description: "drt-tools-nmu-list – BinNMU a list of packages"
---

<p>drt-tools-nmu-list – BinNMU a list of packages</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools nmu-list &lt;-m|--message&gt; [--bp] [--dw] [--extra-depends] [-v|--verbose]... [-q|--quiet]... [-s|--suite] [-a|--architecture] [-h|--help] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>BinNMU a list of packages</p>
<p>This command reads a list of source packages from stdin or a given file and takes it as input to produce/schedule commands to binNMU those packages. The command is able to handle both version-less lists and versioned source packages formatted as `source_version`.</p>
<p>If an architecture is specified, but the package to be rebuilt produces a `Multi-Arch: same` binary, a binNMU for `ANY` will be scheduled instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>Message for binNMUs</dd> 
<dt><b>--bp</b> <i>&lt;BUILD_PRIORITY&gt;</i></dt> 
<dd>Build priority <p>If specified, the binNMUs are scheduled with the given build priority. Builds with a positive priority will be built earlier.</p> </dd> 
<dt><b>--dw</b> <i>&lt;DEP_WAIT&gt;</i></dt> 
<dd>Dependency-wait <p>If specified, the builds will wait until the given dependency relation is satisfied.</p> </dd> 
<dt><b>--extra-depends</b> <i>&lt;EXTRA_DEPENDS&gt;</i></dt> 
<dd>Extra dependencies <p>If specified, the given dependency will be installed during the build.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>-s</b>, <b>--suite</b> <i>&lt;SUITE&gt;</i> [default: unstable]</dt> 
<dd>Suite for binNMUs</dd> 
<dt><b>-a</b>, <b>--architecture</b> <i>&lt;ARCHITECTURE&gt;</i></dt> 
<dd>Architectures for binNMUs <p>If no architectures are specified, the binNMUs are scheduled with ANY. Otherwise, the architectures specified here are taken. The option supports the special architecture `ANY` as well as removing architectures from `ANY` by specifying `-$arch`.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>INPUT</i>]</dt> 
<dd>Input file with a list of packages <p>If not specified, the list of packages will be read from the standard input.</p> </dd>
</dl>
