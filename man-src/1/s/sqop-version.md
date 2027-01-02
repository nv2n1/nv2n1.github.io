---
title: "sqop-version(1)"
name: "sqop-version"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-version/"
description: "sqop-version – Prints version information"
---

<p>sqop-version – Prints version information</p> <h2>SYNOPSIS</h2>
<pre><code>sqop version [--backend] [--extended] [--sop-spec] [--sopv] [--debug] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Prints version information.</p>
<p>Invoked without arguments, returns name and version of the SOP implementation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--backend</b></dt> 
<dd>Returns name and version of the primary underlying OpenPGP toolkit</dd> 
<dt><b>--extended</b></dt> 
<dd>Returns multiple lines of name and version information. <p>The first line is the name and version of the SOP implementation, but the rest have no defined structure.</p> </dd> 
<dt><b>--sop-spec</b></dt> 
<dd>Returns the latest version of the SOP spec that is implemented</dd> 
<dt><b>--sopv</b></dt> 
<dd>Returns &quot;1.0\n&quot; if the sopv subset is implemented</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
