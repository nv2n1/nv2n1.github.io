---
title: "ascii85(1)"
name: "ascii85"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii85/"
description: "ascii85 – encodes or decodes files using Ascii85 ruby library"
---

<p>ascii85 – encodes or decodes files using Ascii85 ruby library</p> <h2>SYNOPSIS</h2>
<pre><code>ascii85 [OPTIONS] FILES</code></pre><h2>DESCRIPTION</h2>
<p>Ascii85 (also called &quot;Base85&quot;) is a form of binary-to-text encoding, which is mainly used in Adobe's PostScript and PDF format.</p>
<p><b>ascii85</b> is a command line utility, modeled after <b><a href="/docs/linux/man/1-base64/">base64</a></b>(1) from the GNU coreutils, can encode text files to Ascii85 or decode Ascii85 files to text, and then print the result to the standard output.</p>
<p>If no file is given on the command line, <b>ascii85</b> reads from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b>, <b>--wrap</b> COLUMN</dt> 
<dd>Wrap lines at COLUMN. Default is 80, use 0 for no wrapping</dd> 
<dt><b>-d</b>, <b>--decode</b></dt> 
<dd>Decode the input</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a usage message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information</dd>
</dl> <h2>AUTHORS</h2>
<p><b>ascii85</b> has been developed by Johannes Holzfuß.</p>
<p>This manual page has been written for the Debian Project by Cédric Boutillier (but may used by others).</p>
