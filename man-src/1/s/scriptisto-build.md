---
title: "scriptisto-build(1)"
name: "scriptisto-build"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptisto-build/"
description: "scriptisto-build – Build a script without running"
---

<p>scriptisto-build – Build a script without running</p> <h2>SYNOPSIS</h2>
<pre><code>scriptisto build [-b|--build-mode] [-h|--help] &lt;SCRIPT_SRC&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Build a script without running</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--build-mode</b>=<i>BUILD_MODE</i></dt> 
<dd>Build mode. If unset, only builds if necessary. &quot;source&quot; - to rebuild each time. &quot;full&quot; to fully re-fetch Docker image and run `build_once_cmd`</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information</dd> 
<dt>&lt;<i>SCRIPT_SRC</i>&gt;</dt> 
<dd>A path to a script to build</dd>
</dl>
