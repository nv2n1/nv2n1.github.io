---
title: "ivcat(1)"
name: "ivcat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ivcat/"
description: "ivcat – concatenates and converts Inventor files"
---

<p>ivcat – concatenates and converts Inventor files</p> <h2>SYNOPSIS</h2>
<pre><code>ivcat [-bfht] [-o file] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>ivcat</i> reads each <i>file</i> in sequence and then writes each out. If no input file is given, or a filename of &quot;-&quot; is specified, <i>ivcat</i> reads from the standard input file. The input files must be valid Open Inventor 3D Interchange Format files (1.0 or 2.0).</p>
<p>The following command line options are allowed:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Write out the files in binary Inventor format. The default is to write out the files in Inventor's ASCII format.</dd> 
<dt><b>-f</b></dt> 
<dd>Remove all <i>SoFile</i> nodes. This has the effect of condensing hierarchical files into a single file.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>Send the output to the given file, instead of to the standard output.</dd> 
<dt><b>-t</b></dt> 
<dd>Expand SoTexture2 nodes to explictly include the texture data rather than a file name.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert from binary to ASCII Inventor</p>
<dl> 
 
<dd><b>ivcat &lt; binaryfile.iv &gt; asciifile.iv</b></dd>
</dl>
<p>To convert from ASCII to binary Inventor:</p>
<dl> 
 
<dd><b>ivcat -b &lt; asciifile.iv &gt; binaryfile.iv</b></dd>
</dl> <h2>SOURCE CODE</h2>
<p>Note that the source code to <i>ivcat</i> comes with the <i>Open Inventor 3d Toolkit.</i></p> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample Inventor data files /usr/share/src/Inventor/tools/ivcat/* - Source to ivcat</p> <h2>SEE ALSO</h2>
<p>inventor, ivview, noodle, SceneViewer, gview</p>
