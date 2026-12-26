---

title: "hwloc-patch(1)"
name: "hwloc-patch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-patch/"
description: "hwloc-patch – Apply a topology difference to an existing XML topology"
---

<p>hwloc-patch – Apply a topology difference to an existing XML topology</p> <h2>SYNOPSIS</h2>
<p>hwloc-patch [options] [&lt;topology.xml&gt; | refname] [&lt;diff.xml&gt; | -] [&lt;output.xml&gt; | -]</p><p>hwloc-patch [options] [&lt;topology.xml&gt; | refname] [&lt;diff.xml&gt; | -]</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-R --reverse</b></dt> 
<dd>Reverse the sense the difference file.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Check if the patch applies, but do not actually write the result.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-patch loads the difference between two topologies from a XML file (or from the standard input) and applies it to an existing topology, generating a new, modified one.</p>
<p>The XML difference may have been computed earlier with hwloc-diff or hwloc-compress-dir.</p>
<p>If &lt;output.xml&gt; is given, the new, modified topology is stored in that new file. If <b>-</b> is given as an output, the modified topology is sent to stdout. If no output is given, &lt;topology.xml&gt; is modified in place.</p>
<p>If <b>refname</b> is given instead of &lt;topology.xml&gt;, the input topology filename is automatically guessed by reading the refname field of the XML diff file. By default hwloc-diff generates XML diffs with the right reference topology filename (without any path prefix).</p>
<p>If <b>-</b> is given instead of &lt;diff.xml&gt;, the topology difference is read from the standard input.</p>
<p><b>NOTE:</b> If some application-specific userdata were been exported to the input XMLs, they will be ignored and discarded from the output because hwloc has no way to understand and patch them.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-patch utility.</p> <h2>EXAMPLES</h2>
<p>hwloc-patch's operation is best described through several examples.</p>
<p>Apply a XML topology difference file to an existing topology:</p>
<p> <br/> $ hwloc-patch fourmi023.xml diff.xml fourmi023-new.xml</p>
<p>Check if a XML topology difference file could apply to an existing topology but do not apply it:</p>
<p> <br/> $ hwloc-patch --dry-run fourmi023.xml diff.xml</p>
<p>Apply a XML topology difference file whose refname field contains the right input topology:</p>
<p> <br/> $ hwloc-patch refname diff.xml fourmi023-new.xml</p>
<p>Apply a XML topology from the standard intput:</p>
<p> <br/> $ cat diff.xml | hwloc-patch fourmi023.xml - fourmi023-new.xml</p>
<p>Directly compute the difference between two topologies and apply it to another one, in place:</p>
<p> <br/> $ hwloc-diff fourmi023.xml fourmi024.xml | hwloc-patch fourmi025.xml -</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful execution, hwloc-patch outputs the modified topology. The return value is 0.</p>
<p>hwloc-patch also returns nonzero if any kind of error occurs, such as (but not limited to) failure to parse the command line.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), <a href="/docs/linux/man/1-hwloc-diff/">hwloc-diff</a>(1), <a href="/docs/linux/man/1-hwloc-compress-dir/">hwloc-compress-dir</a>(1)</p>
