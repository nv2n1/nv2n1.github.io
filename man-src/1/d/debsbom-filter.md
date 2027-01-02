---
title: "debsbom-filter(1)"
name: "debsbom-filter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-filter/"
description: "debsbom-filter – debsbom filter command"
---

<p>debsbom-filter – debsbom filter command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom filter [-h] [-t {cdx,spdx}] [--sources] [--binaries] [--validate]
               [-p PACKAGE]
               bomin bomout</code></pre><h2>DESCRIPTION</h2>
<p>Filter sbom</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd> 
<dt><b>bomout</b></dt> 
<dd>sbom output file. Use '-' to write to stdout</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--sources=False</b></dt> 
<dd>operate only on source packages (skip binaries)</dd> 
<dt><b>--binaries=False</b></dt> 
<dd>operate only on binary packages (skip sources)</dd> 
<dt><b>--validate=False</b></dt> 
<dd>validate generated SBOM (only for SPDX)</dd> 
<dt><b>-p<b>,</b><b> --package</b></b></dt> 
<dd>filter the SBOM by only including the package and its dependency subgraph</dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
