---

title: "istanbul(1)"
name: "istanbul"
section: "1"
letter: "i"
url: "/docs/linux/man/1-istanbul/"
description: "istanbul – a JS code coverage tool written in JS"
---

<p>istanbul – a JS code coverage tool written in JS</p> <h2>SYNOPSIS</h2>
<pre><code>istanbul help config | &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Available commands are:</p>
<dl> 
<dt>check-coverage</dt> 

<dd>checks overall/per-file coverage against thresholds from coverage JSON files. Exits 1 if thresholds are not met, 0 otherwise</dd></dl>
<dl> 
<dt>cover</dt> 

<dd>transparently adds coverage information to a node command. Saves coverage.json and reports at the end of execution</dd></dl>
<dl> 
<dt>help</dt> 

<dd>shows help</dd></dl>
<dl> 
<dt>instrument</dt> 

<dd>instruments a file or a directory tree and writes the instrumented code to the desired output location</dd></dl>
<dl> 
<dt>report</dt> 

<dd>writes reports for coverage JSON objects produced in a previous run</dd></dl>
<dl> 
<dt>test</dt> 

<dd>cover a node command only when npm_config_coverage is set. Use in an `npm test` script for conditional coverage</dd></dl>
<p>Command names can be abbreviated as long as the abbreviation is unambiguous.</p> <h2>SEE ALSO</h2>
<p>tap(1)</p>
