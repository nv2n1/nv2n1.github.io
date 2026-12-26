---

title: "clambc(1)"
name: "clambc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clambc/"
description: "clambc – Bytecode Analysis and Testing Tool"
---

<p>clambc – Bytecode Analysis and Testing Tool</p> <h2>SYNOPSIS</h2>
<pre><code>clambc &lt;file&gt; [function] [param1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Bytecode signatures are a platform independent executable plugin format that extend ClamAV's malware detection capabilities. This tool is provided for signature authors and ClamAV developers to test bytecode signatures and bytecode runtime performance. **Caution**: You should NEVER run bytecode signatures from untrusted sources. Doing so may result in arbitrary code execution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b> <b>-h</b></dt> 
<dd>Show help.</dd> 
<dt><b>--version</b> <b>-V</b></dt> 
<dd>Show version</dd> 
<dt><b>--debug</b></dt> 
<dd>Show debug.</dd> 
<dt><b>--force-interpreter</b> <b>-f</b></dt> 
<dd>Force using the interpreter instead of the JIT.</dd> 
<dt><b>--trust-bytecode</b> <b>-t</b></dt> 
<dd>Trust loaded bytecode (default yes).</dd> 
<dt><b>--info</b> <b>-i</b></dt> 
<dd>Print information about bytecode.</dd> 
<dt><b>--printsrc</b> <b>-p</b></dt> 
<dd>Print bytecode source.</dd> 
<dt><b>--printbcir</b> <b>-c</b></dt> 
<dd>Print IR of bytecode signature.</dd> 
<dt><b>--input</b> <b>-r</b></dt> 
<dd>Input file to run the bytecode on.</dd> 
<dt><b>--trace</b> &lt;level&gt; <b>-T</b></dt> 
<dd>Set bytecode trace level 0..7 (default 7).</dd> 
<dt><b>--no-trace-showsource</b></dt> 
<dd>Don't show source line during tracing.</dd> 
<dt><b>--statistics=bytecode</b></dt> 
<dd>Collect and print bytecode execution statistics.</dd> 
<dt>file</dt> 
<dd>File to test.</dd>
</dl> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;, Kevin Lin &lt;klin@sourcefire.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-clamscan/">clamscan</a>(1), <a href="/docs/linux/man/1-sigtool/">sigtool</a>(1)</p>
