---
title: "freesrp-ctl(1)"
name: "freesrp-ctl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freesrp-ctl/"
description: "freesrp-ctl – FreeSRP configuration tool"
---

<p>freesrp-ctl – FreeSRP configuration tool</p> <h2>DESCRIPTION</h2>
<p>usage: freesrp-ctl [options] [id] options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print usage and exit</dd> 
<dt><b>--list</b>, <b>-l</b></dt> 
<dd>List serial numbers of connected FreeSRPs</dd> 
<dt><b>--interactive</b>, <b>-i</b></dt> 
<dd>Run in interactive mode</dd> 
<dt><b>--fpga=</b>/path/to/bitstream.bin</dt> 
<dd>Load the FPGA with the specified bitstream</dd> 
<dt><b>--fx3=</b>/path/to/firmware.img</dt> 
<dd>Upload firmware to a Cypress EZ-USB FX3</dd>
</dl> <h3>id:</h3>
<dl> 
 
<dd>(optional) the serial number of the device to connect to.</dd>
</dl> <h2>SEE ALSO</h2>
<p>freesrp-io(1)</p>
