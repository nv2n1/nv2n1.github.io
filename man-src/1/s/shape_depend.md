---
title: "shape_depend(1)"
name: "shape_depend"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shape_depend/"
description: "shape_depend – shapeTools RMS determine source-include dependencies"
---

<p>shape_depend – shapeTools RMS determine source-include dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>shape depend [VERSIONS=&lt;selection_rule&gt;] [variants]</code></pre><h2>DESCRIPTION</h2>
<p>The shape release management system requires for each node system a file named <i>Dependencies</i>, listing the source-derived dependencies of the node components. <i>shape depend</i> automatically determines these dependencies and creates an appropriate Dependencies file. The dependencies have the form of regular Makefile target-dependents lines without associated build action.</p>
<p> <br/> <b>Note:</b> shape depend only works for development of C programs. It additionally requires a C compiler supporting the <i>-M</i> (generate Makefile dependencies) option. If this is not the case in your development project, you must either rewrite the action associated with the depend target (in $(SHAPELIBPATH)/stdtargets) or maintain the Dependencies files manually. <br/>
</p>
<p>The <i>VERSIONS</i> macro defines the version selection rule to be used. Default is <i>most_recent</i>. See shape_stdrul(7) or the $(SHAPELIBPATH)/stdrules file for other possible settings. You may also use self defined version selection rules as VERSIONS rule.</p>
<p>If your development environment contains variant definitions, in especially variant definitions that modify the list of source components to be used during a build operation, you may also need to specify one or more <i>variants</i> to be set. The project wide variant raster is defined in $(SHAPELIBPATH)/stdvar. Check this file and the default variant settings in your Shapefile before invoking shape depend.</p> <h2>INCONVENIENCES</h2>
<p>Regeneration of the Dependencies file due to structural changes of the node system has to be triggered manually. Shape RMS doesn't recognize such changes.</p>
<p>Variant specific Dependencies files (necessary when simultaneousky developing structurally different variants) are not supported. In this case you have to run shape depend prior to each build action.</p> <h2>FILES</h2>
<p>$(SHAPELIBPATH)/stdrules <br/> $(SHAPELIBPATH)/stdtargets <br/> $(SHAPELIBPATH)/stdvar</p> <h2>SEE ALSO</h2>
<p>shape_RMS (1)</p>
