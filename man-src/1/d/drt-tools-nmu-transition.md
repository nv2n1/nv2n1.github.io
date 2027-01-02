---
title: "drt-tools-nmu-transition(1)"
name: "drt-tools-nmu-transition"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-nmu-transition/"
description: "drt-tools-nmu-transition – Prepare and schedule binNMUs for a transition"
---

<p>drt-tools-nmu-transition – Prepare and schedule binNMUs for a transition</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools nmu-transition &lt;-m|--message&gt; [--bp] [--dw] [--extra-depends] [-v|--verbose]... [-q|--quiet]... [-s|--suite] [-a|--architecture] [-h|--help] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Prepare and schedule binNMUs for a transition.</p>
<p>This command expects a list of packages with their respective versions from ben. Each line should look like this:</p>
<p>haskell-pandoc-citeproc [build logs] (0.17.0.1-1) ✘ ✘ ✘ ✘ ✘ ✘ ✘ ✘ ✘</p>
<p>Note that any information from ben except the source package and the version are ignored. Per default, binNMUs are scheduled with ANY in unstable.</p>
<p>The list of packages can be either given on the standard input or they are read from a file.</p> <h2>OPTIONS</h2>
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
