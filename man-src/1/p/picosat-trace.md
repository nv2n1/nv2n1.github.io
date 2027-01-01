---
title: "picosat.trace(1)"
name: "picosat-trace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picosat-trace/"
description: "picosat – SAT solver with proof and core support"
---

<p>picosat – SAT solver with proof and core support</p> <h2>SYNOPSIS</h2>
<pre><code>picosat [options] input-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>picosat</b> command.</p>
<p><b>picosat</b> is a SAT solver with proof and core capabilities. Use the <b>picosat.trace</b> binary to actually use these capabilities (these incur some overhead).</p> <h2>OPTIONS</h2>
<p><b>-h</b> Show summary of options.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>print version and exit</dd> 
<dt><b>--config</b></dt> 
<dd>print build configuration and exit</dd> 
<dt><b>-v</b></dt> 
<dd>enable verbose output</dd> 
<dt><b>-f</b></dt> 
<dd>ignore invalid header</dd> 
<dt><b>-n</b></dt> 
<dd>do not print satisfying assignment</dd> 
<dt><b>-p</b></dt> 
<dd>print formula in DIMACS format and exit</dd> 
<dt><b>-i &lt;0/1&gt;</b></dt> 
<dd>force FALSE respectively TRUE as default phase</dd> 
<dt><b>-a &lt;lit&gt;</b></dt> 
<dd>start with an assumption</dd> 
<dt><b>-l &lt;limit&gt;</b></dt> 
<dd>set decision limit</dd> 
<dt><b>-s &lt;seed&gt;</b></dt> 
<dd>set random number generator seed</dd> 
<dt><b>-o &lt;output&gt;</b></dt> 
<dd>set output file</dd> 
<dt><b>-t &lt;trace&gt;</b></dt> 
<dd>generate compact proof trace file (use picosat.trace, see above).</dd> 
<dt><b>-T &lt;trace&gt;</b></dt> 
<dd>generate extended proof trace file (use picosat.trace, see above).</dd> 
<dt><b>-r &lt;trace&gt;</b></dt> 
<dd>generate reverse unit propagation proof file (use picosat.trace, see above).</dd> 
<dt><b>-c &lt;core&gt;</b></dt> 
<dd>generate clausal core file in DIMACS format (use picosat.trace, see above).</dd> 
<dt><b>-V &lt;core&gt;</b></dt> 
<dd>generate file listing core variables</dd> 
<dt><b>-U &lt;core&gt;</b></dt> 
<dd>generate file listing used variables</dd>
</dl> <h2>AUTHOR</h2>
<p>picosat was written by Armin Biere &lt;biere@jku.at&gt;.</p>
<p>This manual page was written by Michael Tautschnig &lt;mt@debian.org&gt;, for the Debian project (but may be used by others).</p>
