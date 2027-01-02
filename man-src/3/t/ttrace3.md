---
title: "ttrace3(3)"
name: "ttrace3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttrace3/"
description: "ttrace – Trace-based interpreter initialization"
---

<p>ttrace – Trace-based interpreter initialization</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 9.0</p><p>package require thread ?3.0?</p><p>ttrace::eval arg ?arg ...?</p><p>ttrace::enable</p><p>ttrace::disable</p><p>ttrace::cleanup</p><p>ttrace::update ?epoch?</p><p>ttrace::getscript</p><p>ttrace::atenable cmd arglist body</p><p>ttrace::atdisable cmd arglist body</p><p>ttrace::addtrace cmd arglist body</p><p>ttrace::addscript name body</p><p>ttrace::addresolver cmd arglist body</p><p>ttrace::addcleanup body</p><p>ttrace::addentry cmd var val</p><p>ttrace::getentry cmd var</p><p>ttrace::getentries cmd ?pattern?</p><p>ttrace::delentry cmd</p><p>ttrace::preload cmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package creates a framework for on-demand replication of the interpreter state across threads in an multithreading application. It relies on the mechanics of Tcl command tracing and the Tcl <b>unknown</b> command and mechanism.</p>
<p>The package requires Tcl threading extension but can be alternatively used stand-alone within the AOLserver, a scalable webserver from America Online.</p>
<p>In a nutshell, a short sample illustrating the usage of the ttrace with the Tcl threading extension:</p> <pre>    % package require ttrace
    3.0.1
    % set t1 [thread::create {package require ttrace; thread::wait}]
    tid0x1802800
    % ttrace::eval {proc test args {return test-[thread::id]}}
    % thread::send $t1 test
    test-tid0x1802800
    % set t2 [thread::create {package require ttrace; thread::wait}]
    tid0x1804000
    % thread::send $t2 test
    test-tid0x1804000
</pre> <p>As seen from above, the <b>ttrace::eval</b> and <b>ttrace::update</b> commands are used to create a thread-wide definition of a simple Tcl procedure and replicate that definition to all, already existing or later created, threads.</p> <h2>USER COMMANDS</h2>
<p>This section describes user-level commands. Those commands can be used by script writers to control the execution of the tracing framework.</p>
<dl> 
<dt><b>ttrace::eval</b> <i>arg</i> ?arg ...?</dt> 
<dd>This command concatenates given arguments and evaluates the resulting Tcl command with trace framework enabled. If the command execution was ok, it takes necessary steps to automatically propagate the trace epoch change to all threads in the application. For AOLserver, only newly created threads actually receive the epoch change. For the Tcl threading extension, all threads created by the extension are automatically updated. If the command execution resulted in Tcl error, no state propagation takes place. <p>This is the most important user-level command of the package as it wraps most of the commands described below. This greatly simplifies things, because user need to learn just this (one) command in order to effectively use the package. Other commands, as described below, are included mostly for the sake of completeness.</p> </dd> 
<dt><b>ttrace::enable</b></dt> 
<dd>Activates all registered callbacks in the framework and starts a new trace epoch. The trace epoch encapsulates all changes done to the interpreter during the time traces are activated.</dd> 
<dt><b>ttrace::disable</b></dt> 
<dd>Deactivates all registered callbacks in the framework and closes the current trace epoch.</dd> 
<dt><b>ttrace::cleanup</b></dt> 
<dd>Used to clean-up all on-demand loaded resources in the interpreter. It effectively brings Tcl interpreter to its pristine state.</dd> 
<dt><b>ttrace::update</b> ?epoch?</dt> 
<dd>Used to refresh the state of the interpreter to match the optional trace ?epoch?. If the optional ?epoch? is not given, it takes the most recent trace epoch.</dd> 
<dt><b>ttrace::getscript</b></dt> 
<dd>Returns a synthesized Tcl script which may be sourced in any interpreter. This script sets the stage for the Tcl <b>unknown</b> command so it can load traced resources from the in-memory database. Normally, this command is automatically invoked by other higher-level commands like <b>ttrace::eval</b> and <b>ttrace::update</b>.</dd>
</dl> <h2>CALLBACK COMMANDS</h2>
<p>A word upfront: the package already includes callbacks for tracing following Tcl commands: <b>proc</b>, <b>namespace</b>, <b>variable</b>, <b>load</b>, and <b>rename</b>. Additionally, a set of callbacks for tracing resources (object, classes) for the XOTcl v1.3.8+, an OO-extension to Tcl, is also provided. This gives a solid base for solving most of the real-life needs and serves as an example for people wanting to customize the package to cover their specific needs.</p>
<p>Below, you can find commands for registering callbacks in the framework and for writing callback scripts. These callbacks are invoked by the framework in order to gather interpreter state changes, build in-memory database, perform custom-cleanups and various other tasks.</p>
<dl> 
<dt><b>ttrace::atenable</b> <i>cmd</i> <i>arglist</i> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated at <b>ttrace::enable</b>. Registered callbacks are activated on FIFO basis. The callback definition includes the name of the callback, <i>cmd</i>, a list of callback arguments, <i>arglist</i> and the <i>body</i> of the callback. Effectively, this actually resembles the call interface of the standard Tcl <b>proc</b> command.</dd> 
<dt><b>ttrace::atdisable</b> <i>cmd</i> <i>arglist</i> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated at <b>ttrace::disable</b>. Registered callbacks are activated on FIFO basis. The callback definition includes the name of the callback, <i>cmd</i>, a list of callback arguments, <i>arglist</i> and the <i>body</i> of the callback. Effectively, this actually resembles the call interface of the standard Tcl <b>proc</b> command.</dd> 
<dt><b>ttrace::addtrace</b> <i>cmd</i> <i>arglist</i> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated for tracing the Tcl <b>cmd</b> command. The callback definition includes the name of the Tcl command to trace, <i>cmd</i>, a list of callback arguments, <i>arglist</i> and the <i>body</i> of the callback. Effectively, this actually resembles the call interface of the standard Tcl <b>proc</b> command.</dd> 
<dt><b>ttrace::addscript</b> <i>name</i> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated for building a Tcl script to be passed to other interpreters. This script is used to set the stage for the Tcl <b>unknown</b> command. Registered callbacks are activated on FIFO basis. The callback definition includes the name of the callback, <i>name</i> and the <i>body</i> of the callback.</dd> 
<dt><b>ttrace::addresolver</b> <i>cmd</i> <i>arglist</i> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated by the overloaded Tcl <b>unknown</b> command. Registered callbacks are activated on FIFO basis. This callback is used to resolve the resource and load the resource in the current interpreter.</dd> 
<dt><b>ttrace::addcleanup</b> <i>body</i></dt> 
<dd>Registers Tcl callback to be activated by the <b>trace::cleanup</b>. Registered callbacks are activated on FIFO basis.</dd> 
<dt><b>ttrace::addentry</b> <i>cmd</i> <i>var</i> <i>val</i></dt> 
<dd>Adds one entry to the named in-memory database.</dd> 
<dt><b>ttrace::getentry</b> <i>cmd</i> <i>var</i></dt> 
<dd>Returns the value of the entry from the named in-memory database.</dd> 
<dt><b>ttrace::getentries</b> <i>cmd</i> ?pattern?</dt> 
<dd>Returns names of all entries from the named in-memory database.</dd> 
<dt><b>ttrace::delentry</b> <i>cmd</i></dt> 
<dd>Deletes an entry from the named in-memory database.</dd> 
<dt><b>ttrace::preload</b> <i>cmd</i></dt> 
<dd>Registers the Tcl command to be loaded in the interpreter. Commands registered this way will always be the part of the interpreter and not be on-demand loaded by the Tcl <b>unknown</b> command.</dd>
</dl> <h2>DISCUSSION</h2>
<p>Common introspective state-replication approaches use a custom Tcl script to introspect the running interpreter and synthesize another Tcl script to replicate this state in some other interpreter. This package, on the contrary, uses Tcl command traces. Command traces are registered on selected Tcl commands, like <b>proc</b>, <b>namespace</b>, <b>load</b> and other standard (and/or user-defined) Tcl commands. When activated, those traces build an in-memory database of created resources. This database is used as a resource repository for the (overloaded) Tcl <b>unknown</b> command which creates the requested resource in the interpreter on demand. This way, users can update just one interpreter (master) in one thread and replicate that interpreter state (or part of it) to other threads/interpreters in the process.</p>
<p>Immediate benefit of such approach is the much smaller memory footprint of the application and much faster thread creation. By not actually loading all necessary procedures (and other resources) in every thread at the thread initialization time, but by deferring this to the time the resource is actually referenced, significant improvements in both memory consumption and thread initialization time can be achieved. Some tests have shown that memory footprint of an multithreading Tcl application went down more than three times and thread startup time was reduced for about 50 times. Note that your mileage may vary. Other benefits include much finer control about what (and when) gets replicated from the master to other Tcl thread/interpreters.</p> <h2>SEE ALSO</h2>
<p>thread, tpool, tsv</p> <h2>KEYWORDS</h2>
<p>command tracing, introspection</p>
