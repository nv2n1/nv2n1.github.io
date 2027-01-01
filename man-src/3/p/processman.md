---
title: "processman(3)"
name: "processman"
section: "3"
letter: "p"
url: "/docs/linux/man/3-processman/"
description: "processman – Tool for automating the period callback of commands"
---

<p>processman – Tool for automating the period callback of commands</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require twapi 3.1</p><p>package require cron 1.1</p><p>package require processman ?0.8?</p><p>::processman::find_exe name</p><p>::processman::kill id</p><p>::processman::kill_all</p><p>::processman::killexe name</p><p>::processman::onexit id cmd</p><p>::processman::priority id level</p><p>::processman::process_list</p><p>::processman::process_list id</p><p>::processman::spawn id cmd args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>processman</b> package provides a Pure-tcl set of utilities to manage child processes in a platform-generic nature.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::processman::find_exe</b> <i>name</i></dt> 
<dd>Locate an executable by the name of <i>name</i> in the system path. On windows, also add the .exe extention if not given.</dd> 
<dt><b>::processman::kill</b> <i>id</i></dt> 
<dd>Kill a child process <i>id</i>.</dd> 
<dt><b>::processman::kill_all</b></dt> 
<dd>Kill all processes spawned by this program</dd> 
<dt><b>::processman::killexe</b> <i>name</i></dt> 
<dd>Kill a process identified by the executable. On Unix, this triggers a killall. On windows, <b>twapi::get_process_ids</b> is used to map a name one or more IDs, which are then killed.</dd> 
<dt><b>::processman::onexit</b> <i>id</i> <i>cmd</i></dt> 
<dd>Arrange to execute the script <i>cmd</i> when this programe detects that process <i>id</i> as terminated.</dd> 
<dt><b>::processman::priority</b> <i>id</i> <i>level</i></dt> 
<dd>Mark process <i>id</i> with the priorty <i>level</i>. Valid levels: low, high, default. <p>On Unix, the process is tagged using the <b>nice</b> command.</p> <p>On Windows, the process is modifed via the <b>twapi::set_priority_class</b></p> </dd> 
<dt><b>::processman::process_list</b></dt> 
<dd>Return a list of processes that have been triggered by this program, as well as a boolean flag to indicate if the process is still running.</dd> 
<dt><b>::processman::process_list</b> <i>id</i></dt> 
<dd>Return true if process <i>id</i> is still running, false otherwise.</dd> 
<dt><b>::processman::spawn</b> <i>id</i> <i>cmd</i> <i>args</i></dt> 
<dd>Start a child process, identified by <i>id</i>. <i>cmd</i> is the name of the command to execute. <i>args</i> are arguments to pass to that command.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>odie</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>odie, processman</p> <h2>CATEGORY</h2>
<p>System</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
