---

title: "ztee(1)"
name: "ztee"
section: "1"
letter: "z"
url: "/docs/linux/man/1-ztee/"
description: "ztee – output buffer and splitter"
---

<p><b>ztee</b> - output buffer and splitter</p> <h2>SYNOPSIS</h2>
<pre><code>ztee [ OPTIONS... ] [ FILE... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>ZTee</i> is an output buffer and splitter for use with ZMap output data. ZTee should be used whenever ZMap is piped into an application scanner, placed between ZMap and the application scanner. ZTee writes the transformed output to stdout, and writes the original output to FILE.</p>
<p>See <b>--help</b> for examples.</p> <h2>CSV PROCESSING AND RAW MODE</h2>
<p><i>ZTee</i> operates by default on CSV-format output from ZMap. It only outputs IP addresses (from the input´s <b>ip</b> or <b>saddr</b> field) to stdout, while writing all input to the output file. ZTee does not print the first line of input to stdout, since that row is the CSV header.</p>
<p>To operate on data in any other format, pass the <b>--raw</b> flag. In raw mode, ztee behaves like tee: it will not transform or attempt to parse the input data.</p> <h2>OPTIONS</h2> <h3>BASIC OPTIONS</h3>
<dl> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Ignore input formatting and pass through raw input. This causes ztee to behave exactly like tee, with the addition of buffering.</dd> 
<dt><b>--success-only</b></dt> 
<dd>Only write to stdout rows where success=1 or success=true. Invalid in combination with <b>--raw</b>.</dd> 
<dt><b>-m</b>, <b>--monitor</b></dt> 
<dd>Print monitor data to stderr</dd> 
<dt><b>-u</b>, <b>--status-updates-file</b></dt> 
<dd>Write status updates (monitor data) to the given file, in CSV format</dd> 
<dt><b>-l</b>, <b>--log-file=name</b></dt> 
<dd>Write errors etc. to the given file. If none, ZTee logs to stderr.</dd>
</dl> <h3>ADDITIONAL OPTIONS</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version  </dd>
</dl>
