---

title: "cal3d_converter(1)"
name: "cal3d_converter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cal3d_converter/"
description: "cal3d_converter – convert cal3d files from / to binary and XML (version 0.11.0)"
---

<p>cal3d_converter – convert cal3d files from / to binary and XML (version 0.11.0)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cal3d_converter source destination</code></pre><h2>DESCRIPTION</h2>
<p>A source or destination cal3d file is either a skeleton (.xsf or .csf), a mesh (.xmf or .cmf), an animation (.xaf or .caf) or a material (.xrf or .crf). The files with an extension starting with an <b>x</b> denote XML files (.xsf, .xmf, .xaf, xrf) and the files with an extension starting with a <b>c</b> denot binary files (.csf, .cmf, .caf, .crf).</p>
<p>If the <i>source</i> is a file of a given type, the <i>destination</i> is expected to be a file of the same type.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>cal3d_converter skeleton.csf skeleton.xsf</b></dt> 
<dd>Convert the skeleton.csf skeleton file from binary format to XML format.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Loic Dachary &lt;loic@gnu.org&gt;</p>
