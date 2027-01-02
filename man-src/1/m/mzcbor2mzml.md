---
title: "mzcbor2mzml(1)"
name: "mzcbor2mzml"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mzcbor2mzml/"
description: "mzcbor2mzml – Convert files in mzCBOR format to files in a mzML standard"
---

<p>mzcbor2mzml - Convert files in mzCBOR format to files in a mzML standard</p> <h2>SYNOPSIS</h2>
<p>mzcbor2mzml -i &lt;input_file&gt; -o &lt;output_file&gt;</p><pre><code>mzcbor2mzml -o &lt;output_file&gt; - (to read data from stdin)</code></pre><h2>DESCRIPTION</h2>
<p>The mzcbor2mzml command line interface program performs the conversion of files from the CBOR-based format (mzCBOR) format that replicates the structure of the mzML-formatted file to the mzML standard.</p>
<p>The Concise Binary Object Representation (CBOR) is a binary data format designed by the Internet Engineering Task Force (IETF, RFC 8949). Its aim is to increase processing and transfer speeds, albeit at the cost of human data readability.</p>
<p>The use of this format as a replacement for mzML is intended not only to save storage space but also because of speed benefits during parsing and processing.</p> <dl> 
<dt>1.</dt> 
<dd>Input</dd>
</dl> <ul> <li>A mass spectrometry data file in the mzCBOR format</li> <li>Or a directory containing mzCBOR files : all file names ending with *.mzcbor will be converted and written to the output directory</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>Output</dd>
</dl> <ul> <li>A mass spectrometry data file in the mzML format</li> <li>If the input is a directory, then the path provided should be also a directory to store each converted mzCBOR files in mzML</li>
</ul>
<h2>OPTIONS</h2>
<p>-h [ --help ] Print the help message.</p>
<p>-v [ --version ] Print the version of the sotfware.</p> <h2>MAN PAGE PRODUCTION</h2>
<p>This man page was written by Filippo Rusconi &lt;&lt;lopippo@debian.org&gt;&gt; for the Debian package.</p> <h2>Author</h2>
<p>Filippo Rusconi &lt;lopippo.debian.org&gt;</p> <h2>Copyright</h2>
<p>Olivier Langella &amp; Filippo Rusconi</p>
