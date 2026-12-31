---

title: "fst2vcd(1)"
name: "fst2vcd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst2vcd/"
description: "fst2vcd – Converts FST files to VCD"
---

<p>fst2vcd – Converts FST files to VCD</p> <h2>SYNTAX</h2>
<p>fst2vcd [<i>option</i>]... [<i>FSTFILE</i>]</p> <h2>DESCRIPTION</h2>
<p>Converts FST files to VCD files. If an output filename is not specified, the VCD is emitted to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f,--fstname</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify FST input filename.</dd> 
<dt><b>-o,--output</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify optional VCD output filename.</dd> 
<dt><b>-e,--extensions</b></dt> 
<dd>Emit FST extensions to VCD. Enabling this may create VCD files unreadable by other tools. This is generally intended to be used as a debugging tool when developing FST writer interfaces to simulators.</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Display help then exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<dl> 
<dt>fst2vcd filename.fst</dt> 
<dd>The VCD conversion is emitted to stdout.</dd>
</dl> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-vcd2fst/">vcd2fst</a></i>(1) <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
