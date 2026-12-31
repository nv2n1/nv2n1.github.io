---

title: "fstminer(1)"
name: "fstminer"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstminer/"
description: "fst2miner – Data mining of FST files"
---

<p>fst2miner – Data mining of FST files</p> <h2>SYNTAX</h2>
<p>fstminer [<i>option</i>]... [<i>FSTFILE</i>]</p> <h2>DESCRIPTION</h2>
<p>Mines FST files for specific data values and generates gtkwave save files to stdout for future reload.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d,--dumpfile</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify FST input dumpfile.</dd> 
<dt><b>-m,--match</b> &lt;<i>value</i>&gt;</dt> 
<dd>Specifies &quot;bitwise&quot; match data (binary, real, string)</dd> 
<dt><b>-x,--hex</b> &lt;<i>value</i>&gt;</dt> 
<dd>Specifies hexadecimal match data that will automatically be converted to binary for searches</dd> 
<dt><b>-n,--namesonly</b></dt> 
<dd>Indicates that only facnames should be printed in a gtkwave savefile compatible format. By doing this, the file can be used to specify which traces are to be imported into gtkwave.</dd> 
<dt><b>-c,--comprehensive</b></dt> 
<dd>Indicates that results are not to stop after the first match. This can be used to extract all the matching values in the trace.</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Show help screen.</dd>
</dl> <h2>EXAMPLES</h2>
<p>fstminer dumpfile.fst --hex 20470000 -n</p>
<dl> 
<dt>This attempts to match the hex value 20470000 across all facilities and when the value is encountered, the facname only is printed to stdout in order to generate a gtkwave compatible save file.</dt> 

</dl> <h2>LIMITATIONS</h2>
<p><i>fstminer</i> only prints the first time a value is encountered for a specific net. This is done in order to cut down on the size of output files and to aid in following data such as addresses through a simulation model.</p> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-vztminer/">vztminer</a></i>(1) <i><a href="/docs/linux/man/1-lxt2miner/">lxt2miner</a></i>(1) <i><a href="/docs/linux/man/1-fst2vcd/">fst2vcd</a></i>(1) <i><a href="/docs/linux/man/1-vcd2fst/">vcd2fst</a></i>(1) <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
