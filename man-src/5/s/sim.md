---
title: "sim(5)"
name: "sim"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sim/"
description: "sim – format of .sim files read by esim, crystal, etc."
---

<p>sim – format of .sim files read by esim, crystal, etc.</p>
 <h2>DESCRIPTION</h2>
<p>The simulation tools <i>crystal</i>(1) and <i>esim</i>(1) accept a circuit description in <b>.sim</b> format. There is a single <b>.sim</b> file for the entire circuit, unlike Magic's <i><a href="/docs/linux/man/5-ext/">ext</a></i>(5) format in which there is a <b>.ext</b> file for every cell in a hierarchical design.</p>
<p>A <b>.sim</b> file consists of a series of lines, each of which begins with a key letter. The key letter beginning a line determines how the remainder of the line is interpreted. The following are the list of key letters understood.</p>
<dl> 
<dt><b>| units: <i>s</i><b> tech: </b><i>tech</i> format: <i>MIT|LBL|SU</i></b></dt> 
<dd>If present, this must be the first line in the <b>.sim</b> file. It identifies the technology of this circuit as <i>tech</i> and gives a scale factor for units of linear dimension as <i>s</i>. All linear dimensions appearing in the <b>.sim</b> file are multiplied by <i>s</i> to give centimicrons. The format field signifies the sim variant. MIT and SU are compatible and understood by all tools. LBL is understood only by gemini(1).</dd> 
<dt><i>type g s d l w x y <b>g=</b><i>gattrs </i><b>s=</b><i>sattrs </i><b>d=</b><i>dattrs</i></i></dt> 
<dd>Defines a transistor of type <i>type</i>. Currently, <i>type</i> may be <b>e</b> or <b>d</b> for NMOS, or <b>p</b> or <b>n</b> for CMOS. The name of the node to which the gate, source, and drain of the transistor are connected are given by <i>g</i>, <i>s</i>, and <i>d</i> respectively. The length and width of the transistor are <i>l</i> and <i>w</i>. The next two tokens, <i>x</i> and <i>y</i>, are optional. If present, they give the location of a point inside the gate region of the transistor. The last three tokens are the attribute lists for the transistor gate, source, and drain. If no attributes are present for a particular terminal, the corresponding attribute list may be absent (i.e, there may be no <b>g=</b> field at all). The attribute lists <i>gattrs</i>, etc. are comma-separated lists of labels. The label names should not include any spaces, although some tools can accept label names with spaces if they are enclosed in double quotes. <b>In version 6.4.5 and later</b> the default format produced by ext2sim is SU. In this format the attribute of the gate starting with S_ is the substrate node of the fet. The attributes of the gate, and source and substrate starting with A_, P_ are the area and perimeter (summed for that node only once) of the source and drain respectively. This addition to the format is backwards compatible.</dd> 
<dt><b>C <i>n1 n2 cap</i></b></dt> 
<dd>Defines a capacitor between nodes <i>n1</i> and <i>n2</i>. The value of the capacitor is <i>cap</i> femtofarads. <b>NOTE:</b> since many analysis tools compute transistor gate capacitance themselves from the transistor's area and perimeter, the capacitance between a node and substrate (GND!) normally does not include the capacitance from transistor gates connected to that node. If the <b>.sim</b> file was produced by <i><a href="/docs/linux/man/1-ext2sim/">ext2sim</a></i>(1), check the technology file that was used to produce the original <b>.ext</b> files to see whether transistor gate capacitance is included or excluded; see ``Magic Maintainer's Manual #2: The Technology File'' for details.</dd> 
<dt><b>R <i>node res</i></b></dt> 
<dd>Defines the lumped resistance of node <i>node</i> to be <i>res</i> ohms. This construct is only interpreted by a few programs.</dd> 
<dt><b>r <i>node1 node2 res</i></b></dt> 
<dd>Defines an explicit resistor between nodes <i>node1</i> and <i>node2</i> of resistance <i>res</i> ohms. This construct is only interpreted by a few programs.</dd> 
<dt><b>N <i>node darea dperim parea pperim marea mperim</i></b></dt> 
<dd>As an alternative to computed capacitances, some tools expect the total perimeter and area of the polysilicon, diffusion, and metal in each node to be reported in the <b>.sim</b> file. The <b>N</b> construct associates diffusion area <i>darea</i> (in square centimicrons) and diffusion perimeter <i>dperim</i> (in centimicrons) with node <i>node</i>, polysilicon area <i>parea</i> and perimeter <i>pperim</i>, and metal area <i>marea</i> and perimeter <i>mperim</i>. <i>This construct is technology dependent and obsolete.</i></dd> 
<dt><b>A <i>node attr</i></b></dt> 
<dd>Associates attribute <i>attr</i> for node <i>node</i>. The string <i>attr</i> should contain no blanks.</dd> 
<dt><b>= <i>node1 node2</i></b></dt> 
<dd>Each node in a <b>.sim</b> file is named implicitly by having it appear in a transistor definition. All node names appearing in a <b>.sim</b> file are assumed to be distinct. Some tools, such as <i>esim</i>(1), recognize aliases for node names. The <b>=</b> construct allows the name <i>node2</i> to be defined as an alias for the name <i>node1</i>. Aliases defined by means of this construct may not appear anywhere else in the <b>.sim</b> file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>crystal(1), esim(1), <a href="/docs/linux/man/1-ext2sim/">ext2sim</a>(1), sim2spice(1), <a href="/docs/linux/man/5-ext/">ext</a>(5)</p>
