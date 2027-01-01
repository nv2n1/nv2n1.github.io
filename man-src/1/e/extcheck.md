---
title: "extcheck(1)"
name: "extcheck"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extcheck/"
description: "extcheck – check hierarchical ext(5) files for global node connectivity and summarize number of fets, nodes, etc."
---

<p>extcheck – check hierarchical <i><a href="/docs/linux/man/5-ext/">ext</a></i>(5) files for global node connectivity and summarize number of fets, nodes, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>extcheck [ -c cthresh ] [ -p path ] [ -r rthresh ] [ -s sym=value ] [ -C ] [ -R ] [ -S symfile ] [ -T tech ] root</code></pre><h2>DESCRIPTION</h2>
<p><i>Extcheck</i> will read an extracted circuit in the hierarchical <i><a href="/docs/linux/man/5-ext/">ext</a></i>(5) representation produced by Magic, check to ensure that all global nodes (those to which a label ending in an exclamantion point is attached) are fully connected in the layout, and then print a count of the number of various items (nodes, fets, etc) encountered while flattening the circuit. The root of the tree to be processed is the file <i>root</i><b>.ext</b>; it and all the files it references are recursively flattened.</p>
<p>The following options are recognized:</p>
<dl> 
<dt><b>-c <i>cthresh</i></b></dt> 
<dd>Set the capacitance threshold to <i>cthresh</i> femtofarads. <i>Extcheck</i> will count the number of explicit internodal capacitors greater than <i>cthresh</i>, the number of nodes whose capacitance is greater than <i>cthresh</i>, as well as the total number of nodes. (Other programs such as <i><a href="/docs/linux/man/1-ext2sim/">ext2sim</a></i>(1) use this option as a threshold value below which a capacitor will not be output). The default value for <i>cthresh</i> is 10 femtofarads.</dd> 
<dt><b>-p <i>path</i></b></dt> 
<dd>Normally, the path to search for <b>.ext</b> files is determined by looking for <b>path</b> commands in first ~cad/lib/magic/sys/.magic, then ~/.magic, then .magic in the current directory. If <b>-p</b> is specified, the colon-separated list of directories specified by <i>path</i> is used instead. Each of these directories is searched in turn for the <b>.ext</b> files in a design.</dd> 
<dt><b>-r <i>rthresh</i></b></dt> 
<dd>Set the resistance threshold to <i>rthresh</i> ohms. Similar in function to <b>-c</b>, but for resistances. The default value for <i>rthresh</i> is 10 ohms.</dd> 
<dt><b>-s <i>sym</i><b>=</b><i>value</i><b></b></b></dt> 
<dd>It's possible to use special attributes attached to transistor gates to control the length and width of transistors explicitly, rather than allowing them to be determined by the extractor. These attributes are of the form <b>ext:w=</b><i>width</i><b>^</b> or <b>ext:l=</b><i>length</i><b>^</b>, where <i>width</i> or <i>length</i> can either be numeric, or textual. (The trailing ``<b>^</b>'' indicates that these are transistor gate attributes). If textual, they are treated as symbols which can be assigned a numeric value at the time <i>ext2sim</i> is run. The <b>-s</b> flag is used to assign numeric values to symbols. If a textual symbol appears in one of the above attributes, but isn't given a numeric value via <b>-s</b> (or <b>-S</b> below), then it is ignored; otherwise, the transistor's length or width is set to the numeric value defined for that symbol. <i>(This option is not currently used by extcheck,</i> <i>but it is common to <a href="/docs/linux/man/1-ext2sim/">ext2sim</a>(1) and other</i> <i>tools that are written using the extflat(3) library)</i></dd> 
<dt><b>-C</b></dt> 
<dd>Set the capacitance threshold to infinity. Because this avoids any internodal capacitance processing, all tools will run faster when this flag is given.</dd> 
<dt><b>-R</b></dt> 
<dd>Set the resistance threshold to infinity.</dd> 
<dt><b>-S <i>symfile</i></b></dt> 
<dd>Each line in the file <i>symfile</i> is of the form <i>sym</i><b>=</b><i>value</i>, just like the argument to the <b>-s</b> flag above; the lines are interpreted in the same fashion. <i>(This option is not currently used by extcheck,</i> <i>but it is common to ext2sim et. al.)</i></dd> 
<dt><b>-T <i>tech</i></b></dt> 
<dd>Set the technology in the output <b>.sim</b> file to <i>tech</i>. This overrides any technology specified in the root <b>.ext</b> file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ext2dlys(1), <a href="/docs/linux/man/1-ext2sim/">ext2sim</a>(1), <a href="/docs/linux/man/1-ext2spice/">ext2spice</a>(1), <a href="/docs/linux/man/1-magic/">magic</a>(1), rsim(1), sim2spice(1), <a href="/docs/linux/man/5-ext/">ext</a>(5), <a href="/docs/linux/man/5-sim/">sim</a>(5)</p>
 <h2>AUTHOR</h2>
<p>Walter Scott</p>
 <h2>BUGS</h2>
<p>The <b>-s</b> mechanism is incomplete; it should allow quantities other than transistor lengths and widths to be specified.</p>
