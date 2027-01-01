---
title: "oometa(3)"
name: "oometa"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oometa/"
description: "oometa – oo::meta A data registry for classess"
---

<p>oometa – oo::meta A data registry for classess</p> <h2>SYNOPSIS</h2>
<p>oo::meta::info</p><p>oo::meta::info branchget ?key? ?...?</p><p>oo::meta::info branchset ?key...? key value</p><p>oo::meta::info dump class</p><p>oo::meta::info class is type ?args?</p><p>oo::meta::info class merge ?dict? ?dict? ?...?</p><p>oo::meta::info class rebuild</p><p>oo::meta::metadata class</p><p>oo::define meta</p><p>oo::class method meta</p><p>oo::object method meta</p><p>oo::object method meta cget ?field? ?...? field</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>oo::meta</b> package provides a data registry service for TclOO classes.</p> <h2>USAGE</h2> <pre>oo::class create animal {
  meta set biodata animal: 1
}
oo::class create mammal {
  superclass animal
  meta set biodata mammal: 1
}
oo::class create cat {
  superclass mammal
  meta set biodata diet: carnivore
}
cat create felix
puts [felix meta dump biodata]
&gt; animal: 1 mammal: 1 diet: carnivore
felix meta set biodata likes: {birds mice}
puts [felix meta get biodata]
&gt; animal: 1 mammal: 1 diet: carnivore likes: {bird mice}
# Modify a class
mammal meta set biodata metabolism: warm-blooded
puts [felix meta get biodata]
&gt; animal: 1 mammal: 1 metabolism: warm-blooded diet: carnivore likes: {birds mice}
# Overwrite class info
felix meta set biodata mammal: yes
puts [felix meta get biodata]
&gt; animal: 1 mammal: yes metabolism: warm-blooded diet: carnivore likes: {birds mice}
</pre> <h2>CONCEPT</h2>
<p>The concept behind <b>oo::meta</b> is that each class contributes a snippet of <i>local</i> data. When <b>oo::meta::metadata</b> is called, the system walks through the linear ancestry produced by <b>oo::meta::ancestors</b>, and recursively combines all of that local data for all of a class' ancestors into a single dict. Instances of oo::object can also combine class data with a local dict stored in the <i>meta</i> variable.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>oo::meta::info</b></dt> 
<dd><b>oo::meta::info</b> is intended to work on the metadata of a class in a manner similar to if the aggregate pieces where assembled into a single dict. The system mimics all of the standard dict commands, and addes the following:</dd> 
<dt><b>oo::meta::info branchget</b> ?<i>key</i>? ?...?</dt> 
<dd>Returns a dict representation of the element at <i>args</i>, but with any trailing : removed from field names.</dd>
</dl> <pre>::oo::meta::info $myclass set option color {default: green widget: colorselect}
puts [::oo::meta::info $myclass get option color]
&gt; {default: green widget: color}
puts [::oo::meta::info $myclass branchget option color]
&gt; {default green widget color}
</pre> <dl> 
<dt><b>oo::meta::info branchset</b> ?<i>key...</i>? <i>key</i> <i>value</i></dt> 
<dd>Merges <i>dict</i> with any other information contaned at node ?<i>key...</i>?, and adding a trailing : to all field names.</dd>
</dl> <pre>::oo::meta::info $myclass branchset option color {default green widget colorselect}
puts [::oo::meta::info $myclass get option color]
&gt; {default: green widget: color}
</pre> <dl> 
<dt><b>oo::meta::info dump</b> <i>class</i></dt> 
<dd>Returns the complete snapshot of a class metadata, as producted by <b>oo::meta::metadata</b></dd> 
<dt><b>oo::meta::info</b> <i>class</i> <b>is</b> <i>type</i> ?<i>args</i>?</dt> 
<dd>Returns a boolean true or false if the element ?<i>args</i>? would match <b>string is</b> <i>type</i> <i>value</i></dd>
</dl> <pre>::oo::meta::info $myclass set constant mammal 1
puts [::oo::meta::info $myclass is true constant mammal]
&gt; 1
</pre> <dl> 
<dt><b>oo::meta::info</b> <i>class</i> <b>merge</b> ?<i>dict</i>? ?<i>dict</i>? ?<i>...</i>?</dt> 
<dd>Combines all of the arguments into a single dict, which is then stored as the new local representation for this class.</dd> 
<dt><b>oo::meta::info</b> <i>class</i> <b>rebuild</b></dt> 
<dd>Forces the meta system to destroy any cached representation of a class' metadata before the next access to <b>oo::meta::metadata</b></dd> 
<dt><b>oo::meta::metadata</b> <i>class</i></dt> 
<dd>Returns an aggregate picture of the metadata for <i>class</i>, combining its <i>local</i> data with the <i>local</i> data from its ancestors.</dd> 
<dt><b>oo::define meta</b></dt> 
<dd>The package injects a command <b>oo::define::meta</b> which works to provide a class in the process of definition access to <b>oo::meta::info</b>, but without having to look the name up.</dd>
</dl> <pre>oo::define myclass {
  meta set foo bar: baz
}
</pre> <dl> 
<dt><b>oo::class method meta</b></dt> 
<dd>The package injects a new method <b>meta</b> into <b>oo::class</b> which works to provide a class instance access to <b>oo::meta::info</b>.</dd> 
<dt><b>oo::object method meta</b></dt> 
<dd>The package injects a new method <b>meta</b> into <b>oo::object</b>. <b>oo::object</b> combines the data for its class (as provided by <b>oo::meta::metadata</b>), with a local variable <i>meta</i> to produce a local picture of metadata. This method provides the following additional commands:</dd> 
<dt><b>oo::object method meta cget</b> ?<i>field</i>? ?<i>...</i>? <i>field</i></dt> 
<dd>Attempts to locate a singlar leaf, and return its value. For single option lookups, this is faster than <b>my meta getnull</b> ?<i>field</i>? ?<i>...</i>? <i>field</i>], because it performs a search instead directly instead of producing the recursive merge product between the class metadata, the local <i>meta</i> variable, and THEN performing the search.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tcloo</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>TOOL, TclOO</p> <h2>CATEGORY</h2>
<p>TclOO</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
