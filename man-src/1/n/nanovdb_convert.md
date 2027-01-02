---
title: "nanovdb_convert(1)"
name: "nanovdb_convert"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nanovdb_convert/"
description: "nanovdb_convert – converts one or more OpenVDB files to a single NanoVDB file"
---

<p>nanovdb_convert – converts one or more OpenVDB files to a single NanoVDB file</p> <h2>SYNOPSIS</h2>
<pre><code>nanovdb_convert [options] *.vdb output.nvdb</code></pre><h2>DESCRIPTION</h2>
<p>Which: converts one or more OpenVDB files to a single NanoVDB file</p>
<p>Usage: ./debian/tmp/usr/bin/nanovdb_convert [options] *.nvdb output.vdb Which: converts one or more NanoVDB files to a single OpenVDB file</p> <h2>OPTIONS</h2>
<p><b>-a</b>,--abs-error float Absolute error tolerance used for variable bit depth quantization <b>-b</b>,--blosc Use BLOSC compression on the output file <b>-c</b>,--checksum mode where mode={none, partial, full} <b>-d</b>,--dither Apply dithering during blocked compression <b>-f</b>,--force Overwrite output file if it already exists <b>--fp4</b> Quantize float grids to 4 bits <b>--fp8</b> Quantize float grids to 8 bits <b>--fp16</b> Quantize float grids to 16 bits <b>--fpN</b> Quantize float grids to variable bit depth (use <b>-a</b> or <b>-r</b> to specify a tolerance) <b>-g</b>,--grid name Convert all grids matching the specified string name <b>-h</b>,--help Prints this message <b>-r</b>,--rel-error float Relative error tolerance used for variable bit depth quantization <b>-s</b>,--stats mode where mode={none, bbox, extrema, all} <b>-v</b>,--verbose Print verbose information to the terminal <b>--version</b> Print version information to the terminal <b>-z</b>,--zip Use ZIP compression on the output file</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
