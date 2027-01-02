---
title: "genwqe_vpdconv(1)"
name: "genwqe_vpdconv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_vpdconv/"
description: "genwqe_vpdconv – IBM Hardware Accelerator Tool."
---

<p>genwqe_vpdconv – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_vpdconv [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print usage information</dd>
</dl>
<p><b>-V</b>, <b>--version</b> print version</p>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>FILE</i></dt> 
<dd>input filename, uses stdin if option is missing</dd>
</dl>
<p><b>-o</b>, <b>--output</b>=<i>FILE</i> output filename, uses stdout if option is missing</p>
<p><b>-v</b>, <b>--verbose</b> verbose mode, multiple v's to increase verbosity</p>
<dl> 
<dt><b>--crcoff</b></dt> 
<dd>do not check and correct crc in output File</dd> 
<dt><b>--reverse</b></dt> 
<dd>takes as input a binaray file and creates a CSV output file</dd>
</dl>
<p>This utility converts a comma separated VPD file (CSV file) for the GenWQE Card to a binary file which can be used for flash programming for VPD data. The CVS input file format (0x102) is fix. Only the data can be changed.</p>
