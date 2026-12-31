---

title: "repo-graph(1)"
name: "repo-graph"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-graph/"
description: "repo-graph – redirecting to DNF repograph Plugin"
---

<p>repo-graph – redirecting to DNF repograph Plugin</p>
<p>Output a full package dependency graph in dot format.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf repograph [&lt;options&gt;] dnf repo-graph [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>repograph</i> is a program that generates a full package dependency list from a repository and outputs it in dot format.</p> <h3>Options</h3>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--repo &lt;repoid&gt;</b></b></dt> 
<dd>Specify repo ids to query, can be specified multiple times (default is all enabled).</dd>
</dl><h2>EXAMPLES</h2>
<p>Output dependency list from all enabled repositories:</p> 
<pre>dnf repograph
</pre>
<p>Output dependency list from rawhide repository:</p> 
<pre>dnf repograph --repoid rawhide
</pre>
<p>Output dependency list from rawhide and koji repository:</p> 
<pre>dnf repo-graph --repoid rawhide --repoid koji
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
