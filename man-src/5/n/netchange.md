---
title: "netchange(5)"
name: "netchange"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netchange/"
description: "netchange – format of netchange files read by irsim."
---

<p>netchange – format of netchange files read by irsim.</p>
 <h2>DESCRIPTION</h2>
<p>A <b>netchange</b> file consists of a series of lines, each of which begins with a key letter. The key letter beginning a line determines how the remainder of the line is interpreted. The following are the list of key letters understood.</p>
<dl> 
<dt><b>| <i>any text</i></b></dt> 
<dd>Lines beginning with a vertical bar are treated as comments and ignored by the program.</dd> 
<dt><b>a<i>dd</i><i> type gate source drain length width [area]</i></b></dt> 
<dd>Add a new transistor of <i>type</i> to the network. Currently, <i>type</i> may be:</dd>
</dl> <dl> 
<dt><b>n</b></dt> 
<dd>n-channel enhancement transistor.</dd> 
<dt><b>p</b></dt> 
<dd>p-channel enhancement transistor.</dd> 
<dt><b>d</b></dt> 
<dd>depletion transistor (for NMOS).</dd>
</dl> <p>The names of the nodes to which the gate, source, and drain of the transistor are connected are given by <i>gate,</i> <i>source,</i> and <i>drain</i> respectively. The length and width of the transistor are given by <i>length</i> and <i>width</i> respectively. The <i>area</i> parameter, if given, will use that number as the area for calculating the gate capacitance. <i>Length</i> and <i>width</i> should be given in lambda units, <i>area</i> should be in lambda ^2 units, these will internally be multiplied by the LAMBDA factor from the configuration (.prm) file.</p> <dl> 
<dt><b>d<b>elete</b><i> type gate source drain length width [area]</i></b></dt> 
<dd>Delete an existing transistor from the net. All the parameters have the same meaning as for the <b>a</b>dd command.</dd> 
<dt><b>m<b>ove </b><i>type gate source drain length width [area] g s d</i></b></dt> 
<dd>Move an existing transistor to a new location the net. <i>type, gate, source, drain, length, width, and area</i> have the same meaning as for the <b>a</b>dd command. <i>g, s,</i> and <i>d</i> are the names of nodes to which the gate, source and drain should be connected. If a particular terminal(s) is not to be re-connected, the name can be specified using an &quot;*&quot;. Any or all of <i>g, s,</i> and <i>d</i> may be &quot;*&quot;. For example, to move the gate of an n-channel transistor from node <i>old</i> to <i>new</i> the following command would be used:</dd>
</dl>
<p>		<b>m n old src_node drn_node 4 2.2 new * *</b></p>
<dl> 
 
<dd>Note that the <i>drain</i> and <i>source</i> terminals, and the <i>g</i> and <i>s</i> terminals are interchangeable; the simulator will know if these are swapped. So the last example could also have been written:</dd>
</dl>
<p>		<b>m n old drn_node src_node 4 2.2 new * *</b></p>
<dl> 
<dt><b>c<b>apacitance </b><i>node value</i></b></dt> 
<dd>Change the capacitance of a node by <i>value</i> picofarads. <i>Value</i> may be negative, thereby decreasing the node's capacitance. <i>Node</i> is the node name.</dd> 
<dt><b>N <i>node metal-area poly-area diff-area diff-perimeter</i></b></dt> 
<dd>Change the capacitance of <i>node</i> using the area and perimeter information of the metal, polysilicon, and diffusion layers. All the parameters should be in lambda (or lambda ^2 for areas) units, they will internally be converted to the appropriate capacitance as defined in the configuration file. The values can be negative to decrease the capacitance.</dd> 
<dt><b>M <i>node M2A M2P MA MP PA PP DA DP PDA PDP</i></b></dt> 
<dd>Change the capacitance of <i>node,</i> using the following geometrical information:</dd>
</dl>
 <dl> 
<dt><i>M2A</i></dt> 
<dd>area of 2nd-level metal</dd> 
<dt><i>M2P</i></dt> 
<dd>perimeter of 2nd-level metal</dd> 
<dt><i>MA</i></dt> 
<dd>area of 1st-level metal</dd> 
<dt><i>MP</i></dt> 
<dd>perimeter of 1st-level metal</dd> 
<dt><i>PA</i></dt> 
<dd>area of polysilicon</dd> 
<dt><i>PP</i></dt> 
<dd>perimeter of polysilicon</dd> 
<dt><i>DA</i></dt> 
<dd>area of n-diffusion</dd> 
<dt><i>DP</i></dt> 
<dd>perimeter of n-diffusion</dd> 
<dt><i>PDA</i></dt> 
<dd>area of p-diffusion</dd> 
<dt><i>PDP</i></dt> 
<dd>perimeter of p-diffusion</dd>
</dl> <p>All perimeter values should be in lambda units, area values should be in lambda ^2 units. The perimeter measures are half of the actual total perimeter (i.e., they are the sum of the lengths of the top and one side). Again, the values may be negative to decrease the capacitance of the node.</p> <dl> 
<dt><b>t<i>hreshold </i><i>node low high</i></b></dt> 
<dd>Change the threhsold voltages of <i>node.</i> <i>Low</i> and <i>high</i> should be in normalized voltage units (i.e. floating-point numbers in the range 0.0 to 1.0).</dd> 
<dt><b>D<i>elay </i><i>node tplh tphl</i></b></dt> 
<dd>Change the delays for <i>node</i> to be <i>tplh</i> nanoseconds for low-to-high transitions, and <i>tphl</i> ns. for high-to-low transitions. These should be absolute numbers, not relative increments/dercrements.</dd>
</dl>
<dl> 
<dt><b>NOTE:</b></dt> 
<dd>For all commands, only the first letter is significant, the rest of the string will be ignored. They are only shown here for clarity.  </dd>
</dl> <h2>BUGS</h2>
<p>This is an experimental interface for the incremental simulator and is very likely to change in the future.</p>
 <h2>SEE ALSO</h2>
<p>irsim(5) <a href="/docs/linux/man/5-sim/">sim</a>(5) presim(1)</p>
