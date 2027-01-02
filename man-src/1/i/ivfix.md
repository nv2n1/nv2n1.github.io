---
title: "ivfix(1)"
name: "ivfix"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ivfix/"
description: "ivfix – restructures an Inventor object for improved rendering performance"
---

<p>ivfix – restructures an Inventor object for improved rendering performance</p> <h2>SYNOPSIS</h2>
<pre><code>ivfix [ -ahntvV ] [ -d dir ] [infile] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><i>ivfix</i> reads an Inventor object and restructures it to improve the object's rendering performance. <i>ivfix</i> processes the scene graph in two phases:</p>
<dl> 
<dt>Phase 1)</dt> 
<dd>Analyzes the organization of the input scene graph, and tries to sort it a better way to take advantage of coherence. For example, it tries to organize subgraphs by common textures, since switching textures is expensive. Once sorted, it also tries to combine subgraphs so that the final result has fewer nodes.</dd> 
<dt>Phase 2)</dt> 
<dd>&quot;Flattens&quot; the subgraphs that result from the first phase. This tessellates all shapes into triangles that are then organized into triangle strips. For example, two spheres may be combined into one triangle strip.</dd>
</dl>
<p><b>Warning!</b> <i>ivfix</i> does not try to preserve any non-appearance attributes, such as names. It will also remove most engines, animation nodes, and field-to-field connections. <i>ivfix</i> is best run on individual objects, not on entire scenes. When rendered, the output object will be equivalent to the original file, but much of the object hierarchy will be lost.</p>
<p>Note also that the output file may be larger than the input file. For example, a sphere node will be converted into triangle strips.</p>
<p>The following command line options are allowed:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Write an ASCII file. The output file is binary by default.</dd> 
<dt><b>-d dir</b></dt> 
<dd>Add <i>dir</i> to the list of directories to search, e.g. for file nodes.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the usage message.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not generate any normals.</dd> 
<dt><b>-p</b></dt> 
<dd>ivfix usually tries to define properties as SoVertexProperty nodes. This option prevents that.</dd> 
<dt><b>-t</b></dt> 
<dd>Do not generate any texture coordinates.</dd> 
<dt><b>-v</b></dt> 
<dd>(Verbose) Display status information during processing.</dd> 
<dt><b>-V</b></dt> 
<dd>(Very verbose) Display more detailed status information.</dd>
</dl> <h2>SOURCE CODE</h2>
<p>Note that the source code to <i>ivfix</i> comes with the <i>Open Inventor 3d Toolkit.</i></p> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample 3D data files /usr/share/src/Inventor/tools/ivfix/* - Source to ivfix</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd><b>ivfix &lt; slowObject.iv &gt; quickObject.iv</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>inventor, ivview, ivcat, ivinfo, SceneViewer, gview, drop, maze, noodle, revo, showcase, textomatic</p> <h2>KNOWN BUGS</h2>
<p>Ignore flags are not properly handled.</p>
