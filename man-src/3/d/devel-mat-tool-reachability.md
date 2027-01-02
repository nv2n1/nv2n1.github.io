---
title: "Devel::MAT::Tool::Reachability(3)"
name: "devel-mat-tool-reachability"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-reachability/"
description: "\"Devel::MAT::Tool::Reachability\" – analyse how SVs are reachable"
---

<p>&quot;Devel::MAT::Tool::Reachability&quot; – analyse how SVs are reachable</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool determines which SVs are reachable via any known roots and which are not. For reachable SVs, they are classified into several broad categories:</p>
<ul> <li>SVs that directly make up the symbol table.</li> <li>SVs that form the padlist of functions or store the names of lexical variables.</li> <li>SVs that hold the value of lexical variables.</li> <li>User data stored in package globals, lexical variables, or referenced recursively via structures stored in them.</li> <li>Miscellaneous other SVs that are used to implement the internals of the interpreter.</li>
</ul> <h2>SV METHODS</h2>
<p>This tool adds the following SV methods.</p> <h3>reachable</h3>
<pre>   $r = $sv-&gt;reachable;
</pre>
<p>Returns true if the SV is reachable from a known root.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
