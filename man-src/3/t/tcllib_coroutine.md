---
title: "tcllib_coroutine(3)"
name: "tcllib_coroutine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_coroutine/"
description: "coroutine – Coroutine based event and IO handling"
---

<p>coroutine – Coroutine based event and IO handling</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require coroutine 1.4</p><p>coroutine::util after delay</p><p>coroutine::util await varname...</p><p>coroutine::util create arg...</p><p>coroutine::util exit ?status?</p><p>coroutine::util gets chan ?varname?</p><p>coroutine::util gets_safety chan limit varname</p><p>coroutine::util global varname...</p><p>coroutine::util puts ?-nonewline? channel string</p><p>coroutine::util read -nonewline chan ?n?</p><p>coroutine::util socket ?options...? host port</p><p>coroutine::util update ?idletasks?</p><p>coroutine::util vwait varname</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>coroutine</b> package provides coroutine-aware implementations of various event- and channel related commands. It can be in multiple modes:</p>
<dl> 
<dt>[1]</dt> 
<dd>Call the commands through their ensemble, in code which is explicitly written for use within coroutines.</dd> 
<dt>[2]</dt> 
<dd>Import the commands into a namespace, either directly, or through <b>namespace path</b>. This allows the use from within code which is not coroutine-aware per se and restricted to specific namespaces.</dd>
</dl>
<p>A more agressive form of making code coroutine-oblivious than point 2 above is available through the package <b>coroutine::auto</b>, which intercepts the relevant builtin commands and changes their implementation dependending on the context they are run in, i.e. inside or outside of a coroutine.</p> <h2>API</h2>
<p>All the commands listed below are synchronous with respect to the coroutine invoking them, i.e. this coroutine blocks until the result is available. The overall eventloop is not blocked however.</p>
<dl> 
<dt><b>coroutine::util after</b> <i>delay</i></dt> 
<dd>This command delays the coroutine invoking it by <i>delay</i> milliseconds.</dd> 
<dt><b>coroutine::util await</b> <i>varname</i>...</dt> 
<dd>This command is an extension form of the <b>coroutine::util vwait</b> command (see below) which waits on a write to one of many named namespace variables.</dd> 
<dt><b>coroutine::util create</b> <i>arg</i>...</dt> 
<dd>This command creates a new coroutine with an automatically assigned name and causes it to run the code specified by the arguments.</dd> 
<dt><b>coroutine::util exit</b> ?<i>status</i>?</dt> 
<dd>This command exits the current coroutine, causing it to return <i>status</i>. If no status was specified the default <i>0</i> is returned.</dd> 
<dt><b>coroutine::util gets</b> <i>chan</i> ?<i>varname</i>?</dt> 
<dd>This command reads a line from the channel <i>chan</i> and returns it either as its result, or, if a <i>varname</i> was specified, writes it to the named variable and returns the number of characters read.</dd> 
<dt><b>coroutine::util gets_safety</b> <i>chan</i> <i>limit</i> <i>varname</i></dt> 
<dd>This command reads a line from the channel <i>chan</i> up to size <i>limit</i> and stores the result in <i>varname</i>. Of <i>limit</i> is reached before the set first newline, an error is thrown. The command returns the number of characters read.</dd> 
<dt><b>coroutine::util global</b> <i>varname</i>...</dt> 
<dd>This command imports the named global variables of the coroutine into the current scope. From the technical point of view these variables reside in level <b>#1</b> of the Tcl stack. I.e. these are not the regular global variable in to the global namespace, and each coroutine can have their own set, independent of all others.</dd> 
<dt><b>coroutine::util puts</b> ?<b>-nonewline</b>? <i>channel</i> <i>string</i></dt> 
<dd>This commands writes the string to the specified <i>channel</i>. Contrary to the builtin <b>puts</b> this command waits until the <i>channel</i> is writable before actually writing to it.</dd> 
<dt><b>coroutine::util read</b> <b>-nonewline</b> <i>chan</i> ?<i>n</i>?</dt> 
<dd>This command reads <i>n</i> characters from the channel <i>chan</i> and returns them as its result. If <i>n</i> is not specified the command will read the channel until EOF is reached.</dd> 
<dt><b>coroutine::util socket</b> ?<i>options...</i>? <i>host</i> <i>port</i></dt> 
<dd>This command connects to the specified host and port and returns when that is done. Contrary to the builtin command it performs a non-blocking connect in the background. As such, while its blocks the calling coroutine, the overall application is not blocked.</dd> 
<dt><b>coroutine::util update</b> ?<b>idletasks</b>?</dt> 
<dd>This command causes the coroutine invoking it to run pending events or idle handlers before proceeding.</dd> 
<dt><b>coroutine::util vwait</b> <i>varname</i></dt> 
<dd>This command causes the coroutine calling it to wait for a write to the named namespace variable <i>varname</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>coroutine</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>after, channel, coroutine, events, exit, gets, global, green threads, read, threads, update, vwait</p> <h2>CATEGORY</h2>
<p>Coroutine</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010-2015 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
