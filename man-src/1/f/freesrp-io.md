---
title: "freesrp-io(1)"
name: "freesrp-io"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freesrp-io/"
description: "freesrp-io – FreeSRP signal I/O tool"
---

<p>freesrp-io – FreeSRP signal I/O tool</p> <h2>DESCRIPTION</h2>
<p>usage: freesrp-io [options] <b>-ofilename</b></p>
<dl> 
 
<dd>input/output format is complex signed 16-bit</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage and exit</dd>
</dl>
<p><b>-o[filename]</b>, <b>--out</b>=<i>[filename]</i> Output to specified file ('-o-' for stdout)</p>
<dl> 
<dt><b>-i[filename]</b>, <b>--in</b>=<i>[filename]</i></dt> 
<dd>Read from specified file ('-i-' for stdin)</dd> 
<dt><b>--fpga=</b>/path/to/bitstream.bin</dt> 
<dd>Load the FPGA with the specified bitstream</dd> 
<dt><b>-t</b>, <b>--tx</b></dt> 
<dd>Enable the transmitter</dd> 
<dt><b>-l</b>, <b>--loopback</b></dt> 
<dd>Put transceiver in loopback mode</dd> 
<dt><b>-f[freq]</b>, <b>--freq</b>=<i>[freq]</i></dt> 
<dd>Center frequency in hertz (70e6 to 6e9)</dd> 
<dt><b>-b[bw]</b>, <b>--bandwidth</b>=<i>[bw]</i></dt> 
<dd>Bandwidth in hertz (1e6 to 61.44e6)</dd> 
<dt><b>-g[gain]</b>, <b>--gain</b>=<i>[gain]</i></dt> 
<dd>Gain in decibels (0 to 74)</dd>
</dl>
<p>example: freesrp-io <b>-f2</b>.42e9 <b>-b4e6</b> <b>-g30</b> <b>-o-</b></p> <h2>SEE ALSO</h2>
<p>freesrv-ctl(1)</p>
