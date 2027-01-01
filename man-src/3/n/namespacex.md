---
title: "namespacex(3)"
name: "namespacex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-namespacex/"
description: "namespacex – Namespace utility commands"
---

<p>namespacex – Namespace utility commands</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require namespacex ?0.4?</p><p>::namespacex hook add ?namespace? cmdprefix</p><p>::namespacex hook proc ?namespace? arguments body</p><p>::namespacex hook on ?namespace? guardcmdprefix actioncmdprefix</p><p>::namespacex hook next arg...</p><p>::namespacex import fromns cmdname ?newname ...?</p><p>::namespacex info allchildren namespace</p><p>::namespacex info allvars namespace</p><p>::namespacex normalize namespace</p><p>::namespacex info vars namespace ?pattern?</p><p>::namespacex state get namespace</p><p>::namespacex state set namespace dict</p><p>::namespacex state drop namespace</p><p>::namespacex strip prefix namespaces</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a number of utility commands for working with namespaces. The commands fall into four categories:</p>
<dl> 
<dt>[1]</dt> 
<dd>Hook commands provide and manipulate a chain of commands which replaces the single regular <b>namespace unknown</b> handler.</dd> 
<dt>[2]</dt> 
<dd>An import command provides the ability to import any command from another namespace.</dd> 
<dt>[3]</dt> 
<dd>Information commands allow querying of variables and child namespaces.</dd> 
<dt>[4]</dt> 
<dd>State commands provide a means to serialize variable values in a namespace.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>::namespacex hook add</b> ?<i>namespace</i>? <i>cmdprefix</i></dt> 
<dd>Adds the <i>cmdprefix</i> to the chain of unknown command handlers that are invoked when the <i>namespace</i> would otherwise invoke its unknown handler. If <i>namespace</i> is not specified, then <i>cmdprefix</i> is added to the chain of handlers for the namespace of the caller. <p>The chain of <i>cmdprefix</i> are executed in reverse order of addition, <i>i.e.</i> the most recently added <i>cmdprefix</i> is executed first. When executed, <i>cmdprefix</i> has additional arguments appended to it as would any namespace unknown handler.</p> </dd> 
<dt><b>::namespacex hook proc</b> ?<i>namespace</i>? <i>arguments</i> <i>body</i></dt> 
<dd>Adds an anonymous procedure to the chain of namespace unknown handlers for the <i>namespace</i>. <p>If <i>namespace</i> is not specified, then the handler is added to the chain of handlers for the namespace of the caller.</p> <p>The <i>arguments</i> and <i>body</i> are specified as for the core <b>proc</b> command.</p> </dd> 
<dt><b>::namespacex hook on</b> ?<i>namespace</i>? <i>guardcmdprefix</i> <i>actioncmdprefix</i></dt> 
<dd>Adds a guarded action to the chain of namespace unknown handlers for the <i>namespace</i>. <p>If <i>namespace</i> is not specified, then the handler is added to the chain of handlers for the namespace of the caller.</p> <p>The <i>guardcmdprefix</i> is executed first. If it returns a value that can be interpreted as false, then the next unknown hander in the chain is executed. Otherwise, <i>actioncmdprefix</i> is executed and the return value of the handler is the value returned by <i>actioncmdprefix</i>.</p> <p>When executed, both <i>guardcmdprefix</i> and <i>actioncmdprefix</i> have the same additional arguments appended as for any namespace unknown handler.</p> </dd> 
<dt><b>::namespacex hook next</b> <i>arg</i>...</dt> 
<dd>This command is available to namespace hooks to execute the next hook in the chain of handlers for the namespace.</dd> 
<dt><b>::namespacex import fromns</b> <i>cmdname ?</i><i>newname</i> ...?</dt> 
<dd>Imports the command <i>cmdname</i> from the <i>fromns</i> namespace into the namespace of the caller. The <i>cmdname</i> command is imported even if the <i>fromns</i> did not originally export the command. <p>If <i>newname</i> is specified, then the imported command will be known by that name. Otherwise, the command retains is original name as given by <i>cmdname</i>.</p> <p>Additional pairs of <i>cmdname</i> / <i>newname</i> arguments may also be specified.</p> </dd> 
<dt><b>::namespacex info allchildren</b> <i>namespace</i></dt> 
<dd>Returns a list containing the names of all child namespaces in the specified <i>namespace</i> and its children. The names are all fully qualified.</dd> 
<dt><b>::namespacex info allvars</b> <i>namespace</i></dt> 
<dd>Returns a list containing the names of all variables in the specified <i>namespace</i> and its children. The names are all given relative to <i>namespace</i>, and <i>not</i> fully qualified.</dd> 
<dt><b>::namespacex normalize</b> <i>namespace</i></dt> 
<dd>Returns the absolute name of <i>namespace</i>, which is resolved relative to the namespace of the caller, with all unneeded colon characters removed.</dd> 
<dt><b>::namespacex info vars</b> <i>namespace</i> ?<i>pattern</i>?</dt> 
<dd>Returns a list containing the names of all variables in the specified <i>namespace</i>. If the <i>pattern</i> argument is specified, then only variables matching <i>pattern</i> are returned. Matching is determined using the same rules as for <b>string match</b>.</dd> 
<dt><b>::namespacex state get</b> <i>namespace</i></dt> 
<dd>Returns a dictionary holding the names and values of all variables in the specified <i>namespace</i> and its child namespaces. <p>Note that the names are all relative to <i>namespace</i>, and <i>not</i> fully qualified.</p> </dd> 
<dt><b>::namespacex state set</b> <i>namespace</i> <i>dict</i></dt> 
<dd>Takes a dictionary holding the names and values for a set of variables and replaces the current state of the specified <i>namespace</i> and its child namespaces with this state. The result of the command is the empty string.</dd> 
<dt><b>::namespacex state drop</b> <i>namespace</i></dt> 
<dd>Unsets all variables in the specified <i>namespace</i> and its child namespaces. The result of the command is the empty string.</dd> 
<dt><b>::namespacex strip</b> <i>prefix</i> <i>namespaces</i></dt> 
<dd>Each item in <i>namespaces</i> must be the absolute normalized name of a child namespace of namespace <i>prefix</i>. Returns the corresponding list of relative names of child namespaces.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>namespacex</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>extended namespace, info, namespace unknown, namespace utilities, state (de)serialization, unknown hooking, utilities</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 200? Neil Madden (http://wiki.tcl.tk/12790)
Copyright (c) 200? Various (http://wiki.tcl.tk/1489)
Copyright (c) 2010 Documentation, Andreas Kupries
</pre>
