---
title: "cpangraph(1)"
name: "cpangraph"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpangraph/"
description: "cpangraph – Generate dependency chain graphs for CPAN modules"
---

<p>cpangraph – Generate dependency chain graphs for CPAN modules</p> <h2>VERSION</h2>
<p>Version 0.12</p> <h2>SYNOPSIS</h2>
<pre><code>  cpangraph [options] &lt;file&gt;
    Options:
      --help            display a brief help message
      --perl=VERSION    filter those available in Perl core
      --phase=PHASE     filter those needed for a phase (e.g., build)
      --rankdir         controls the GraphViz 'rankdir' variable
      --reverse         graph reverse dependencies (dependents)
      --verbose         display additional debugging information</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the standard output and exits.</dd> 
<dt><b>--perl</b>=VERSION</dt> 
<dd>This displays dependencies which have been available in Perl core since the given VERSION. It does not currently know if a module has been removed from core, but this is an unlikely occurrence. Specify Perl versions in the form:  <pre>  5.008008 # for versions &gt;= 5.8.8
  5.010    # for versions &gt;= 5.10
    </pre> </dd> 
<dt><b>--phase</b>=PHASE</dt> 
<dd>This displays dependencies which are needed for a given module's install or runtime PHASE. Available phases are:</dd>
</dl> <ul> <li>runtime: required whenever the module is used</li> <li>build: required to build the module</li> <li>configure: these are required while preparing the module for build</li>
</ul> 
<dl> 
<dt><b>--rankdir</b></dt> 
<dd>In GraphViz, the 'rankdir' attribute controls the direction that the nodes are linked together. If set, the graph will use left -&gt; right linking of nodes rather than the default up-down linking.</dd> 
<dt><b>--reverse</b></dt> 
<dd>Create a graph of the reverse dependencies of a package (the packages which depend on it, or dependent packages).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display extra output useful during debugging.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This script</b> will use the CPAN Database to build a graph of a package's dependencies or reverse dependencies (dependent packages).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SUPPORT</h2>
<p>For support details, please look at &quot;perldoc CPANDB&quot; and use the corresponding support methods.</p> <h2>LICENSE</h2>
<p>This has the same copyright and licensing terms as CPANDB.</p>
