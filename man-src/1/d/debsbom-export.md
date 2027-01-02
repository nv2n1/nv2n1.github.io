---
title: "debsbom-export(1)"
name: "debsbom-export"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsbom-export/"
description: "debsbom-export – debsbom export command"
---

<p>debsbom-export – debsbom export command</p> <h2>SYNOPSIS</h2>
<pre><code>debsbom export [-h] [-t {cdx,spdx}] [--format {graphml}] [bomin] [out]</code></pre><h2>DESCRIPTION</h2>
<p>Export sbom as graph</p>
<p>Processes an SBOM and converts it to various graph formats. Note, that SPDX SBOMs lead to better results, as they describes inter package relations more precisely. However, some properties like the package section and essential can only be tracked in CycloneDX.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>bomin</b></dt> 
<dd>sbom file(s) to process for 'bomin'. Use '-' to read from stdin</dd> 
<dt><b>out</b></dt> 
<dd>output file (optional)</dd>
</dl>
<p><b>Named Arguments</b></p>
 <dl> 
<dt><b>-t<b>,</b><b> --sbom-type</b></b></dt> 
<dd>SBOM type to process (default: auto-detect), required when reading from stdin <p>Possible choices: cdx, spdx</p> </dd> 
<dt><b>--format='graphml'</b></dt> 
<dd>graph output format (default: 'graphml') <p>Possible choices: graphml</p> </dd>
</dl><h2>SEE ALSO</h2>
<p><b>debsbom-decisions(1)</b>, <b>debsbom-generate(1)</b></p> <h2>DEBSBOM</h2>
<p>Part of the <b>debsbom(1)</b> suite.</p> <h2>Author</h2>
<p>Christoph Steiger, Felix Moessbauer</p> <h2>Copyright</h2>
<p>2025, Siemens</p>
