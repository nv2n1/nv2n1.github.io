---
title: "oarremoveresource(8)"
name: "oarremoveresource"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oarremoveresource/"
description: "oarremoveresource – Remove a resource from the database."
---

<p>oarremoveresource – Remove a resource from the database.</p> <h2>SYNOPSIS</h2>
<pre><code>oarremoveresource &lt;resource_id&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Removes all records in the database, which are related to the resource with id <i>resource_id</i>.</p>
<p>Only resources in the &quot;Dead&quot; state can be removed. Use the <i>oarnodesetting</i> command to change the state of a resource (warning: the <i>oar-server</i> service must be running for the state change to take effect).</p>
<p>Please mind the fact that all history related to the removed resource, including jobs which were executed on it, will disappear.</p> <h2>SEE ALSO</h2>
<p><b>oarnodesetting</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2016 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
