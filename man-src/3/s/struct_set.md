---
title: "struct_set(3)"
name: "struct_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-struct_set/"
description: "struct::set – Procedures for manipulating sets"
---

<p>struct::set – Procedures for manipulating sets</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::set ?2.2.4?</p><p>::struct::set empty set</p><p>::struct::set size set</p><p>::struct::set contains set item</p><p>::struct::set union ?set1...?</p><p>::struct::set intersect ?set1...?</p><p>::struct::set difference set1 set2</p><p>::struct::set symdiff set1 set2</p><p>::struct::set intersect3 set1 set2</p><p>::struct::set equal set1 set2</p><p>::struct::set include svar item</p><p>::struct::set exclude svar item</p><p>::struct::set add svar set</p><p>::struct::set subtract svar set</p><p>::struct::set subsetof A B</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::struct::set</b> namespace contains several useful commands for processing finite sets.</p>
<p>It exports only a single command, <b>struct::set</b>. All functionality provided here can be reached through a subcommand of this command.</p>
<p><i>Note:</i> As of version 2.2 of this package a critcl based C implementation is available. This implementation however requires Tcl 8.4 to run.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::struct::set</b> <b>empty</b> <i>set</i></dt> 
<dd>Returns a boolean value indicating if the <i>set</i> is empty (<b>true</b>), or not (<b>false</b>).</dd> 
<dt><b>::struct::set</b> <b>size</b> <i>set</i></dt> 
<dd>Returns an integer number greater than or equal to zero. This is the number of elements in the <i>set</i>. In other words, its cardinality.</dd> 
<dt><b>::struct::set</b> <b>contains</b> <i>set</i> <i>item</i></dt> 
<dd>Returns a boolean value indicating if the <i>set</i> contains the element <i>item</i> (<b>true</b>), or not (<b>false</b>).</dd> 
<dt><b>::struct::set</b> <b>union</b> ?<i>set1</i>...?</dt> 
<dd>Computes the set containing the union of <i>set1</i>, <i>set2</i>, etc., i.e. &quot;<i>set1</i> + <i>set2</i> + ...&quot;, and returns this set as the result of the command.</dd> 
<dt><b>::struct::set</b> <b>intersect</b> ?<i>set1</i>...?</dt> 
<dd>Computes the set containing the intersection of <i>set1</i>, <i>set2</i>, etc., i.e. &quot;<i>set1</i> * <i>set2</i> * ...&quot;, and returns this set as the result of the command.</dd> 
<dt><b>::struct::set</b> <b>difference</b> <i>set1</i> <i>set2</i></dt> 
<dd>Computes the set containing the difference of <i>set1</i> and <i>set2</i>, i.e. (&quot;<i>set1</i> - <i>set2</i>&quot;) and returns this set as the result of the command.</dd> 
<dt><b>::struct::set</b> <b>symdiff</b> <i>set1</i> <i>set2</i></dt> 
<dd>Computes the set containing the symmetric difference of <i>set1</i> and <i>set2</i>, i.e. (&quot;(<i>set1</i> - <i>set2</i>) + (<i>set2</i> - <i>set1</i>)&quot;) and returns this set as the result of the command.</dd> 
<dt><b>::struct::set</b> <b>intersect3</b> <i>set1</i> <i>set2</i></dt> 
<dd>This command is a combination of the methods <b>intersect</b> and <b>difference</b>. It returns a three-element list containing &quot;<i>set1</i>*<i>set2</i>&quot;, &quot;<i>set1</i>-<i>set2</i>&quot;, and &quot;<i>set2</i>-<i>set1</i>&quot;, in this order. In other words, the intersection of the two parameter sets, and their differences.</dd> 
<dt><b>::struct::set</b> <b>equal</b> <i>set1</i> <i>set2</i></dt> 
<dd>Returns a boolean value indicating if the two sets are equal (<b>true</b>) or not (<b>false</b>).</dd> 
<dt><b>::struct::set</b> <b>include</b> <i>svar</i> <i>item</i></dt> 
<dd>The element <i>item</i> is added to the set specified by the variable name in <i>svar</i>. The return value of the command is empty. This is the equivalent of <b>lappend</b> for sets. If the variable named by <i>svar</i> does not exist it will be created.</dd> 
<dt><b>::struct::set</b> <b>exclude</b> <i>svar</i> <i>item</i></dt> 
<dd>The element <i>item</i> is removed from the set specified by the variable name in <i>svar</i>. The return value of the command is empty. This is a near-equivalent of <b>lreplace</b> for sets.</dd> 
<dt><b>::struct::set</b> <b>add</b> <i>svar</i> <i>set</i></dt> 
<dd>All the element of <i>set</i> are added to the set specified by the variable name in <i>svar</i>. The return value of the command is empty. This is like the method <b>include</b>, but for the addition of a whole set. If the variable named by <i>svar</i> does not exist it will be created.</dd> 
<dt><b>::struct::set</b> <b>subtract</b> <i>svar</i> <i>set</i></dt> 
<dd>All the element of <i>set</i> are removed from the set specified by the variable name in <i>svar</i>. The return value of the command is empty. This is like the method <b>exclude</b>, but for the removal of a whole set.</dd> 
<dt><b>::struct::set</b> <b>subsetof</b> <i>A</i> <i>B</i></dt> 
<dd>Returns a boolean value indicating if the set <i>A</i> is a true subset of or equal to the set <i>B</i> (<b>true</b>), or not (<b>false</b>).</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: set</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>cardinality, difference, emptiness, exclusion, inclusion, intersection, membership, set, symmetric difference, union</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
