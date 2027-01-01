---
title: "page_util_flow(3)"
name: "page_util_flow"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_util_flow/"
description: "page_util_flow – page dataflow/treewalker utility"
---

<p>page_util_flow – page dataflow/treewalker utility</p> <h2>SYNOPSIS</h2>
<p>package require page::util::flow ?0.2?</p><p>package require snit</p><p>::page::util::flow start flowvar nodevar script</p><p>flow visit node</p><p>flow visitl nodelist</p><p>flow visita node...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a single utility command for easy dataflow based manipulation of arbitrary data structures, especially abstract syntax trees.</p> <h2>API</h2>
<dl> 
<dt><b>::page::util::flow</b> <i>start</i> <i>flowvar</i> <i>nodevar</i> <i>script</i></dt> 
<dd>This command contains the core logic to drive the walking of an arbitrary data structure which can partitioned into separate parts. Examples of such structures are trees and graphs. <p>The command makes no assumptions at all about the API of the structure to be walked, except that that its parts, here called <i>nodes</i>, are identified by strings. These strings are taken as is, from the arguments, and the body, and handed back to the body, without modification.</p> <p>Access to the actual data structure, and all decisions regarding which nodes to visit in what order are delegated to the body of the loop, i.e. the <i>script</i>.</p> <p>The body is invoked first for the nodes in the start-set specified via <i>start</i>), and from then on for the nodes the body has requested to be visited. The command stops when the set of nodes to visit becomes empty. Note that a node can be visited more than once. The body has complete control about this.</p> <p>The body is invoked in the context of the caller. The variable named by <i>nodevar</i> will be set to the current node, and the variable named by <i>flowvar</i> will be set to the command of the flow object through which the body can request the nodes to visit next. The API provided by this object is described in the next section, <b>FLOW API</b>.</p> <p>Note that the command makes no promises regarding the order in which nodes are visited, excpt that the nodes requested to be visited by the current iteration will be visited afterward, in some order.</p> </dd>
</dl> <h2>FLOW API</h2>
<p>This section describes the API provided by the flow object made accessible to the body script of <b>::page::util::flow</b>.</p>
<dl> 
<dt><i>flow</i> <b>visit</b> <i>node</i></dt> 
<dd>Invoking this method requests that the node <i>n</i> is visited after the current iteration.</dd> 
<dt><i>flow</i> <b>visitl</b> <i>nodelist</i></dt> 
<dd>Invoking this method requests that all the nodes found in the list <i>nodelist</i> are visited after the current iteration.</dd> 
<dt><i>flow</i> <b>visita</b> <i>node</i>...</dt> 
<dd>This is the variadic arguments form of the method <b>visitl</b>, see above.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>dataflow, graph walking, page, parser generator, text processing, tree walking</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
