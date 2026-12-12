---

title: "ztee(1)"
name: "ztee"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ztee/"
description: "ztee – output buffer and splitter"
---

<p> <code>ztee</code> &#8211; output buffer and splitter</p>
<h2>SYNOPSIS</h2>
<p> ztee [ OPTIONS&#8230; ] [ FILE&#8230; ]</p>
<h2>DESCRIPTION</h2>
<p> <i>ZTee</i> is an output buffer and splitter for use with ZMap output data. ZTee should be used whenever ZMap is piped into an application scanner, placed between ZMap and the application scanner. ZTee writes the transformed output to stdout, and writes the original output to FILE. </p>
<p> See <code>--help</code> for examples.</p>
<h2>OPTIONS</h2>
<h3>BASIC OPTIONS</h3>
<dl>
<dt><code>-r</code>, <code>--raw</code></dt>
<dd> Ignore input formatting and pass through raw input. This causes ztee to behavior identical to tee, except with buffering.</dd>
<dt><code>-m</code>, <code>--monitor</code></dt>
<dd> Print monitor output to stderr</dd>
<dt><code>-u</code>, <code>--status-updates-file</code></dt>
<dd> Write status updates (monitor data) to a file in CSV format</dd>
<dt><code>-l</code>, <code>--log-file=name</code></dt>
<dd> File to log to.</dd></dl>
<h3>ADDITIONAL OPTIONS</h3>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Display help</dd>
<dt><code>-v, --version</code></dt>
<dd> Display version </dd>
</dl>
