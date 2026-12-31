---

title: "smiquery(1)"
name: "smiquery"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smiquery/"
description: "smiquery – query single information from SMI MIB modules"
---

<p>smiquery – query single information from SMI MIB modules</p> <h2>SYNOPSIS</h2>
<pre><code>smiquery [ -Vh ] [ -p module ] command name</code></pre><h2>DESCRIPTION</h2>
<p>The <b>smiquery</b> program is used to query information on a single item from an MIB module, e.g. module meta information or a single type definition.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show the smiquery version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help text and exit. The help text lists all available <b>command</b>s.</dd> 
<dt><b>-p </b><i>module</i><b>, --preload </b><i>module</i><b></b></dt> 
<dd>Preload the module <i>module</i> before reading the main module. This may be helpful if an incomplete main module misses to import some definitions.</dd> 
<dt><i>command name</i></dt> 
<dd>This specifies the kind of information to retrieve (module, imports, revisions, node, parent, compliance, index, members, children, type, or macro) and the item to retrieve.</dd>
</dl>
<p>The module in question is searched along a path, which is initialized by the <b>SMIPATH</b> environment variable or by /usr/share/mibs if <b>SMIPATH</b> is not set. Files with a <b>.sming</b> extension are expected to be (old-style!) SMIng module files. Files with a <b>.my</b> or without any extension are expected to be SMIv1/v2 module files.</p> <h2>EXAMPLE</h2>
<p>This example queries for information on the node ifNumber defined in the module IF-MIB.</p>
<pre>  $ smiquery node IF-MIB::ifNumber
       MibNode: IF-MIB::ifNumber
	   OID: 1.3.6.1.2.1.2.1
	  Type: Integer32
   Declaration: OBJECT-TYPE
      NodeKind: scalar
	Access: read-only
	Status: current
   Description: The number of network interfaces (regardless of their
		current state) present on this system.
</pre> <h2>SEE ALSO</h2>
<p>The <b>libsmi</b>(3) project is documented at <b>http://www.ibr.cs.tu-bs.de/projects/libsmi/</b>.</p> <h2>AUTHOR</h2>
<p>(C) 1999-2004 F. Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
