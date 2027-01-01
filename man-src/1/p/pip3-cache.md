---
title: "pip3-cache(1)"
name: "pip3-cache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-cache/"
description: "pip3-cache – description of pip3 cache command"
---

<p>pip3-cache – description of pip3 cache command</p> <h2>DESCRIPTION</h2>
<p>Inspect and manage pip's wheel cache.</p>
<p>Subcommands:</p> <ul> <li>dir: Show the cache directory.</li> <li>info: Show information about the cache.</li> <li>list: List filenames of packages stored in the cache.</li> <li>remove: Remove one or more package from the cache.</li> <li>purge: Remove all items from the cache.</li>
</ul><p><b>&lt;pattern&gt;</b> can be a glob expression or a package name.</p>
 <h2>USAGE</h2> 
<pre>python -m pip cache dir
python -m pip cache info
python -m pip cache list [&lt;pattern&gt;] [--format=[human, abspath]]
python -m pip cache remove &lt;pattern&gt;
python -m pip cache purge
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--format &lt;list_format&gt;</b></dt> 
<dd>Select the output format among: human (default) or abspath <p>(environment variable: <b>PIP_FORMAT</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
