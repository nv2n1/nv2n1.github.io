---
title: "git-annex-map(1)"
name: "git-annex-map"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-map/"
description: "git-annex-map – generate map of repositories"
---

<p>git-annex-map – generate map of repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git annex map</code></pre><h2>DESCRIPTION</h2>
<p>Helps you keep track of your repositories, and the connections between them, by going out and looking at all the ones it can get to, and generating a Graphviz file displaying it all. If the <b>xdot</b> or <b>dot</b> command is available, it is used to display the file to your screen.</p>
<p>This command only connects to hosts that the host it's run on can directly connect to. It does not try to tunnel through intermediate hosts. So it might not show all connections between the repositories in the network</p>
<p>Also, if connecting to a host requires a password, you might have to enter it several times as the map is being built.</p>
<p>Note that this subcommand can be used to graph any git repository; it is not limited to git-annex repositories.</p> <h2>LEGEND</h2>
<p>Ovals are repositories. White is regular, green is trusted, red is untrusted, and grey is dead.</p>
<p>Arrows between repositories are connections via git remotes.</p>
<p>Light blue boxes are hosts that were mapped, and contain the repositories on that host.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fast</b></dt> 
 
 
<dd>Don't display the generated Graphviz file, but save it for later use.</dd> 
<dt><b>--json</b></dt> 
<dd>Output the map as a JSON object.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
