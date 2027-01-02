---
title: "drt-tools-grep-excuses(1)"
name: "drt-tools-grep-excuses"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drt-tools-grep-excuses/"
description: "drt-tools-grep-excuses – Grep excuses for a list of packages and/or maintainers"
---

<p>drt-tools-grep-excuses – Grep excuses for a list of packages and/or maintainers</p> <h2>SYNOPSIS</h2>
<pre><code>drt-tools grep-excuses [--autopkgtests] [-v|--verbose]... [-q|--quiet]... [-h|--help] &lt;MAINTAINER_PACKAGE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Grep excuses for a list of packages and/or maintainers</p>
<p>This command checks `britney`'s excuses and autoremovals for the given packages and or maintainers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--autopkgtests</b></dt> 
<dd>Currently not implemented <p>This is currently only provided as option for compatibility with `grep-excuses` from `devscripts`.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase logging verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Decrease logging verbosity</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>MAINTAINER_PACKAGE</i>&gt;</dt> 
<dd>The maintainer or package to grep for</dd>
</dl>
