---

title: "vzt2vcd(1)"
name: "vzt2vcd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vzt2vcd/"
description: "vzt2vcd – Converts VZT files to VCD"
---

<p>vzt2vcd – Converts VZT files to VCD</p> <h2>SYNTAX</h2>
<p>vzt2vcd [<i>option</i>]... [<i>VZTFILE</i>]</p> <h2>DESCRIPTION</h2>
<p>Converts VZT files to VCD files. If an output filename is not specified, the VCD is emitted to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v,--vztname</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify VZT input filename.</dd> 
<dt><b>-o,--output</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify optional VCD output filename.</dd> 
<dt><b>-f,--flatearth</b></dt> 
<dd>Emit flattened hierarchies.</dd> 
<dt><b>-c,--coalesce</b></dt> 
<dd>Coalesce bitblasted vectors.</dd> 
<dt><b>-n,--notruncate</b></dt> 
<dd>Do not shorten bitvectors. This disables binary value compression as described in the IEEE-1364 specification. (i.e., all values except for '1' left propagate as a sign bit on vectors which do not fill up their entire declared width)</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Display help then exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<dl> 
<dt>vzt2vcd filename.vzt</dt> 
<dd>The VCD conversion is emitted to stdout.</dd>
</dl> <h2>LIMITATIONS</h2>
<p><i>vzt2vcd</i> does not re-create glitches as these are coalesced together into one value change during the writing of the VZT file.</p> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-vcd2lxt2/">vcd2lxt2</a></i>(1) <i><a href="/docs/linux/man/1-vcd2lxt/">vcd2lxt</a></i>(1) <i><a href="/docs/linux/man/1-lxt2vcd/">lxt2vcd</a></i>(1) <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
