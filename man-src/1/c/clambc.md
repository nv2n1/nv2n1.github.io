---

title: "clambc(1)"
name: "clambc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clambc/"
description: "clambc – Bytecode Analysis and Testing Tool"
---

<p> clambc &#8211; Bytecode Analysis and Testing Tool</p>
<h2>SYNOPSIS</h2>
<p> clambc &lt;file&gt; [function] [param1 &#8230;]</p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>--help</code> <code>-h</code></dt>
<dd> Show help</dd>
<dt><code>--version</code> <code>-V</code></dt>
<dd> Show version</dd>
<dt><code>--debug</code></dt>
<dd> Show debug</dd>
<dt><code>--force-interpreter</code> <code>-f</code></dt>
<dd> Force using the interpreter instead of the JIT</dd>
<dt><code>--trust-bytecode</code> <code>-t</code></dt>
<dd> Trust loaded bytecode (default yes)</dd>
<dt><code>--info</code> <code>-i</code></dt>
<dd> Print information about bytecode</dd>
<dt><code>--printsrc</code> <code>-p</code></dt>
<dd> Print bytecode source</dd>
<dt><code>--printbcir</code> <code>-c</code></dt>
<dd> Print IR of bytecode signature</dd>
<dt><code>--input</code> <code>-r</code></dt>
<dd> Input file to run the bytecode on</dd>
<dt><code>--trace</code> &lt;level&gt; <code>-T</code></dt>
<dd> Set bytecode trace level 0..7 (default 7)</dd>
<dt><code>--no-trace-showsource</code></dt>
<dd> Don&#8217;t show source line during tracing</dd>
<dt><code>--statistics=bytecode</code></dt>
<dd> Collect and print bytecode execution statistics</dd>
<dt>file</dt>
<dd> file to test</dd></dl>
<h2>CREDITS</h2>
<p> Please check the full documentation for credits. </p>
<p> Clam AntiVirus Bytecode Analysis and Testing Tool 0.98 By The ClamAV Team: <a rel="nofollow" href="http://www.clamav.net/about.html#credits">http://www.clamav.net/about.html#credits</a> </p>
<p> (C) 2009-2013 Sourcefire, Inc. </p>
<p> (C) 2014 Cisco Systems, Inc. All Rights Reserved </p>
