---
title: "mzcbor-spectrum2json(1)"
name: "mzcbor-spectrum2json"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mzcbor-spectrum2json/"
description: "mzcbor-spectrum2json – extract spectrum element from mzCBOR and converts it to JSON"
---

<p>mzcbor-spectrum2json - extract spectrum element from mzCBOR and converts it to JSON</p> <h2>SYNOPSIS</h2>
<pre><code>mzcbor-spectrum2json -i &lt;index&gt; &lt;mzcbor_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The mzcbor-spectrum2json command line interface program extracts one spectrum element from an mzCBOR file given its spectrum index and writes this as a JSON data file to the standard output.</p>
<p>The JSON spectrum output mimics the mzML spectrum element structure, but the spectrum binary data array is decoded, uncompressed and simplified to allow direct use of data points.</p>
<p>The Concise Binary Object Representation (CBOR) is a binary data format designed by the Internet Engineering Task Force (IETF, RFC 8949). Its aim is to increase processing and transfer speeds, albeit at the cost of human data readability.</p>
<p>The use of this format as a replacement for mzML is intended not only to save storage space but also because of speed benefits during parsing and processing.</p> <dl> 
<dt>1.</dt> 
<dd>Input</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A mass spectrometry data file in the mzCBOR format</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Output</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A JSON document containing one or more spectrum element</dd>
</dl>
<h2>OPTIONS</h2>
<p>-h [ --help ] Print the help message.</p>
<p>-v [ --version ] Print the version of the sotfware.</p> <h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Olivier Langella &lt;olivier.langella@cnrs.fr&gt; for the Debian package.</p> <h2>Author</h2>
<p>Olivier Langella &lt;olivier.langella@cnrs.fr&gt;</p> <h2>Copyright</h2>
<p>Olivier Langella &amp; Filippo Rusconi</p>
