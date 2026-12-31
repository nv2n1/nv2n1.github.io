---

title: "dshbak(1)"
name: "dshbak"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dshbak/"
description: "dshbak – format output from pdsh command"
---

<p>dshbak – format output from pdsh command</p>
 <h2>SYNOPSIS</h2>
<pre><code>dshbak [OPTION]..</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dshbak</b> program formats <b>pdsh</b> pdsh output for humans. Output from each node is consolidated, the leading &quot;<i>node:</i>&quot; is stripped, and a header block with the node name is added. If the <i>-c</i> option is specified, nodes with identical output are not displayed twice; instead, the header will contain a list of nodes. The list of nodes is further compressed into node ranges if the node names have a numeric suffix.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a summary of command line options.</dd> 
<dt><b>-c</b></dt> 
<dd>Do not display identical output from nodes twice. Instead, print the list of nodes with matching output in the header block.</dd> 
<dt><b>-d </b><i>DIR</i></dt> 
<dd>Write consolidated node output to separate files in output directory <i>DIR</i>. Any existing files will be overwritten.</dd> 
<dt><b>-f</b></dt> 
<dd>With <i>-d</i>, force creation of specified <i>DIR</i>.   </dd>
</dl> <h2>ORIGIN</h2>
<p>A rewrite of IBM <a href="/docs/linux/man/1-dshbak/">dshbak</a>(1) by Jim Garlick <br/> &lt;garlick@llnl.gov&gt; on LLNL's ASCI Blue-Pacific IBM SP system.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdsh/">pdsh</a></b>(1)</p>
