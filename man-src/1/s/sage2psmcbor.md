---
title: "sage2psmcbor(1)"
name: "sage2psmcbor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sage2psmcbor/"
description: "sage2psmcbor – Convert files in JSON Sage result format to files in a CBOR-derived format (psmCBOR)"
---

<p>sage2psmcbor - Convert files in JSON Sage result format to files in a CBOR-derived format (psmCBOR)</p> <h2>SYNOPSIS</h2>
<pre><code>sage2psmcbor -o &lt;output_file&gt; &lt;sage_json_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The sage2psmcbor command line interface program performs the conversion of files from Sage search engine combining JSON and TSV inputs to a CBOR-based format (psmCBOR) that serializes Peptide Spectrum Matches (PSMs).</p>
<p>The Concise Binary Object Representation (CBOR) is a binary data format designed by the Internet Engineering Task Force (IETF, RFC 8949). Its aim is to increase processing and transfer speeds, albeit at the cost of human data readability.</p> <dl> 
<dt>1.</dt> 
<dd>Input</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The Sage search engine JSON output file. It contains the search parameters and The path to the associated Tabulated Separated Value file (TSV) containing PSMs.</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Output</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A PSM results data file in the mzCBOR format</dd>
</dl>
<h2>OPTIONS</h2>
<p>-h [ --help ] Print the help message.</p>
<p>-v [ --version ] Print the version of the sotfware.</p>
<p>-o [ --output ] path to the psmCBOR output file or &quot;-&quot; to write output to stdout.</p> <h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Olivier Langella &lt;olivier.langella@cnrs.fr&gt; for the Debian package.</p> <h2>Author</h2>
<p>Olivier Langella &lt;olivier.langella@cnrs.fr&gt;</p> <h2>Copyright</h2>
<p>Olivier Langella &amp; Filippo Rusconi</p>
