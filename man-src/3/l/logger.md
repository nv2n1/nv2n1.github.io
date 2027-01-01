---
title: "logger(3)"
name: "logger"
section: "3"
letter: "l"
url: "/docs/linux/man/3-logger/"
description: "logger – System to control logging of events."
---

<p>logger – System to control logging of events.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require logger ?0.9.5?</p><p>logger::init service</p><p>logger::import ?-all? ?-force? ?-prefix prefix? ?-namespace namespace? service</p><p>logger::initNamespace ns ?level?</p><p>logger::services</p><p>logger::enable level</p><p>logger::disable level</p><p>logger::setlevel level</p><p>logger::levels</p><p>logger::servicecmd service</p><p>${log}::debug message</p><p>${log}::info message</p><p>${log}::notice message</p><p>${log}::warn message</p><p>${log}::error message</p><p>${log}::critical message</p><p>${log}::alert message</p><p>${log}::emergency message</p><p>${log}::setlevel level</p><p>${log}::enable level</p><p>${log}::disable level</p><p>${log}::lvlchangeproc command</p><p>${log}::lvlchangeproc</p><p>${log}::logproc level</p><p>${log}::logproc level command</p><p>${log}::logproc level argname body</p><p>${log}::services</p><p>${log}::servicename</p><p>${log}::currentloglevel</p><p>${log}::delproc command</p><p>${log}::delproc</p><p>${log}::delete</p><p>${log}::trace command</p><p>${log}::trace on</p><p>${log}::trace off</p><p>${log}::trace status ?procName? ?...?</p><p>${log}::trace add procName ?...?</p><p>${log}::trace add ?-ns? nsName ?...?</p><p>${log}::trace remove procName ?...?</p><p>${log}::trace remove ?-ns? nsName ?...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>logger</b> package provides a flexible system for logging messages from different services, at priority levels, with different commands.</p>
<p>To begin using the logger package, we do the following:</p>
 <pre>    package require logger
    set log [logger::init myservice]
    ${log}::notice &quot;Initialized myservice logging&quot;
    ... code ...
    ${log}::notice &quot;Ending myservice logging&quot;
    ${log}::delete
</pre> <p>In the above code, after the package is loaded, the following things happen:</p>
<dl> 
<dt><b>logger::init</b> <i>service</i></dt> 
<dd>Initializes the service <i>service</i> for logging. The service names are actually Tcl namespace names, so they are separated with '::'. The service name may not be the empty string or only ':'s. When a logger service is initialized, it &quot;inherits&quot; properties from its parents. For instance, if there were a service <i>foo</i>, and we did a <b>logger::init</b> <i>foo::bar</i> (to create a <i>bar</i> service underneath <i>foo</i>), <i>bar</i> would copy the current configuration of the <i>foo</i> service, although it would of course, also be possible to then separately configure <i>bar</i>. If a logger service is initialized and the parent does not yet exist, the parent is also created. The new logger service is initialized with the default loglevel set with <b>logger::setlevel</b>.</dd> 
<dt><b>logger::import</b> ?<b>-all</b>? ?<b>-force</b>? ?<b>-prefix</b> <i>prefix</i>? ?<b>-namespace</b> <i>namespace</i>? <i>service</i></dt> 
<dd>Import the logger service commands into the current namespace. Without the <b>-all</b> option only the commands corresponding to the log levels are imported. If <b>-all</b> is given, all the <b>${log}::cmd</b> style commands are imported. If the import would overwrite a command an error is returned and no command is imported. Use the <b>-force</b> option to force the import and overwrite existing commands without complaining. If the <b>-prefix</b> option is given, the commands are imported with the given <i>prefix</i> prepended to their names. If the <b>-namespace</b> option is given, the commands are imported into the given namespace. If the namespace does not exist, it is created. If a namespace without a leading :: is given, it is interpreted as a child namespace to the current namespace.</dd> 
<dt><b>logger::initNamespace</b> <i>ns</i> ?<i>level</i>?</dt> 
<dd>Convenience command for setting up a namespace for logging. Creates a logger service named after the namespace <i>ns</i> (a :: prefix is stripped), imports all the log commands into the namespace, and sets the default logging level, either as specified by <i>level</i>, or inherited from a service in the parent namespace, or a hardwired default, <b>warn</b>.</dd> 
<dt><b>logger::services</b></dt> 
<dd>Returns a list of all the available services.</dd> 
<dt><b>logger::enable</b> <i>level</i></dt> 
<dd>Globally enables logging at and &quot;above&quot; the given level. Levels are <b>debug</b>, <b>info</b>, <b>notice</b>, <b>warn</b>, <b>error</b>, <b>critical</b>, <b>alert</b>, <b>emergency</b>.</dd> 
<dt><b>logger::disable</b> <i>level</i></dt> 
<dd>Globally disables logging at and &quot;below&quot; the given level. Levels are those listed above.</dd> 
<dt><b>logger::setlevel</b> <i>level</i></dt> 
<dd>Globally enable logging at and &quot;above&quot; the given level. Levels are those listed above. This command changes the default loglevel for new loggers created with <b>logger::init</b>.</dd> 
<dt><b>logger::levels</b></dt> 
<dd>Returns a list of the available log levels (also listed above under <b>enable</b>).</dd> 
<dt><b>logger::servicecmd</b> <i>service</i></dt> 
<dd>Returns the <b>${log}</b> token created by <b>logger::init</b> for this service.</dd> 
<dt><b>${log}::debug</b> <i>message</i></dt> 
 
<dt><b>${log}::info</b> <i>message</i></dt> 
 
<dt><b>${log}::notice</b> <i>message</i></dt> 
 
<dt><b>${log}::warn</b> <i>message</i></dt> 
 
<dt><b>${log}::error</b> <i>message</i></dt> 
 
<dt><b>${log}::critical</b> <i>message</i></dt> 
 
<dt><b>${log}::alert</b> <i>message</i></dt> 
 
<dt><b>${log}::emergency</b> <i>message</i></dt> 
<dd>These are the commands called to actually log a message about an event. <b>${log}</b> is the variable obtained from <b>logger::init</b>.</dd> 
<dt><b>${log}::setlevel</b> <i>level</i></dt> 
<dd>Enable logging, in the service referenced by <b>${log}</b>, and its children, at and above the level specified, and disable logging below it.</dd> 
<dt><b>${log}::enable</b> <i>level</i></dt> 
<dd>Enable logging, in the service referenced by <b>${log}</b>, and its children, at and above the level specified. Note that this does <i>not</i> disable logging below this level, so you should probably use <b>setlevel</b> instead.</dd> 
<dt><b>${log}::disable</b> <i>level</i></dt> 
<dd>Disable logging, in the service referenced by <b>${log}</b>, and its children, at and below the level specified. Note that this does <i>not</i> enable logging above this level, so you should probably use <b>setlevel</b> instead. Disabling the loglevel <b>emergency</b> switches logging off for the service and its children.</dd> 
<dt><b>${log}::lvlchangeproc</b> <i>command</i></dt> 
 
<dt><b>${log}::lvlchangeproc</b></dt> 
<dd>Set the script to call when the log instance in question changes its log level. If called without a command it returns the currently registered command. The command gets two arguments appended, the old and the new loglevel. The callback is invoked after all changes have been done. If child loggers are affected, their callbacks are called before their parents callback.</dd>
</dl> <pre> 	proc lvlcallback {old new} {
 	    puts &quot;Loglevel changed from $old to $new&quot;
 	}
 	${log}::lvlchangeproc lvlcallback
</pre> <dl> 
<dt><b>${log}::logproc</b> <i>level</i></dt> 
 
<dt><b>${log}::logproc</b> <i>level</i> <i>command</i></dt> 
 
<dt><b>${log}::logproc</b> <i>level</i> <i>argname</i> <i>body</i></dt> 
<dd>This command comes in three forms - the third, older one is deprecated and may be removed from future versions of the logger package. The current set version takes one argument, a command to be executed when the level is called. The callback command takes on argument, the text to be logged. If called only with a valid level <b>logproc</b> returns the name of the command currently registered as callback command. <b>logproc</b> specifies which command will perform the actual logging for a given level. The logger package ships with default commands for all log levels, but with <b>logproc</b> it is possible to replace them with custom code. This would let you send your logs over the network, to a database, or anything else. For example:</dd>
</dl> <pre>    proc logtoserver {txt} {
        variable socket
        puts $socket &quot;Notice: $txt&quot;
    }
    ${log}::logproc notice logtoserver
</pre> <dl> 
 
<dd>Trace logs are slightly different: instead of a plain text argument, the argument provided to the logproc is a dictionary consisting of the <b>enter</b> or <b>leave</b> keyword along with another dictionary of details about the trace. These include:</dd>
</dl> <ul> <li><b>proc</b> - Name of the procedure being traced.</li> <li><b>level</b> - The stack level for the procedure invocation (from <b>info</b> <b>level</b>).</li> <li><b>script</b> - The name of the file in which the procedure is defined, or an empty string if defined in interactive mode.</li> <li><b>caller</b> - The name of the procedure calling the procedure being traced, or an empty string if the procedure was called from the global scope (stack level 0).</li> <li><b>procargs</b> - A dictionary consisting of the names of arguments to the procedure paired with values given for those arguments (<b>enter</b> traces only).</li> <li><b>status</b> - The Tcl return code (e.g. <b>ok</b>, <b>continue</b>, etc.) (<b>leave</b> traces only).</li> <li><b>result</b> - The value returned by the procedure (<b>leave</b> traces only).</li>
</ul> <dl> 
<dt><b>${log}::services</b></dt> 
<dd>Returns a list of the registered logging services which are children of this service.</dd> 
<dt><b>${log}::servicename</b></dt> 
<dd>Returns the name of this service.</dd> 
<dt><b>${log}::currentloglevel</b></dt> 
<dd>Returns the currently enabled log level for this service. If no logging is enabled returns <b>none</b>.</dd> 
<dt><b>${log}::delproc</b> <i>command</i></dt> 
 
<dt><b>${log}::delproc</b></dt> 
<dd>Set the script to call when the log instance in question is deleted. If called without a command it returns the currently registered command. For example:</dd>
</dl> <pre>    ${log}::delproc [list closesock $logsock]
</pre> <dl> 
<dt><b>${log}::delete</b></dt> 
<dd>This command deletes a particular logging service, and its children. You must call this to clean up the resources used by a service.</dd> 
<dt><b>${log}::trace</b> <i>command</i></dt> 
<dd>This command controls logging of enter/leave traces for specified procedures. It is used to enable and disable tracing, query tracing status, and specify procedures are to be traced. Trace handlers are unregistered when tracing is disabled. As a result, there is not performance impact to a library when tracing is disabled, just as with other log level commands.</dd>
</dl> <pre>  proc tracecmd { dict } {
      puts $dict
  }
  set log [::logger::init example]
  ${log}::logproc trace tracecmd
  proc foo { args } {
      puts &quot;In foo&quot;
      bar 1
      return &quot;foo_result&quot;
  }
  proc bar { x } {
      puts &quot;In bar&quot;
      return &quot;bar_result&quot;
  }
  ${log}::trace add foo bar
  ${log}::trace on
  foo
# Output:
enter {proc ::foo level 1 script {} caller {} procargs {args {}}}
In foo
enter {proc ::bar level 2 script {} caller ::foo procargs {x 1}}
In bar
leave {proc ::bar level 2 script {} caller ::foo status ok result bar_result}
leave {proc ::foo level 1 script {} caller {} status ok result foo_result}
</pre> <dl> 
<dt><b>${log}::trace</b> <b>on</b></dt> 
<dd>Turns on trace logging for procedures registered through the <b>trace</b> <b>add</b> command. This is similar to the <b>enable</b> command for other logging levels, but allows trace logging to take place at any level. The trace logging mechanism takes advantage of the execution trace feature of Tcl 8.4 and later. The <b>trace</b> <b>on</b> command will return an error if called from earlier versions of Tcl.</dd> 
<dt><b>${log}::trace</b> <b>off</b></dt> 
<dd>Turns off trace logging for procedures registered for trace logging through the <b>trace</b> <b>add</b> command. This is similar to the <b>disable</b> command for other logging levels, but allows trace logging to take place at any level. Procedures are not unregistered, so logging for them can be turned back on with the <b>trace</b> <b>on</b> command. There is no overhead imposed by trace registration when trace logging is disabled.</dd> 
<dt><b>${log}::trace</b> <b>status</b> ?procName? ?...?</dt> 
<dd>This command returns a list of the procedures currently registered for trace logging, or a flag indicating whether or not a trace is registered for one or more specified procedures.</dd> 
<dt><b>${log}::trace</b> <b>add</b> <i>procName</i> ?...?</dt> 
 
<dt><b>${log}::trace</b> <b>add</b> ?-ns? <i>nsName</i> ?...?</dt> 
<dd>This command registers one or more procedures for logging of entry/exit traces. Procedures can be specified via a list of procedure names or namespace names (in which case all procedure within the namespace are targeted by the operation). By default, each name is first interpreted as a procedure name or glob-style search pattern, and if not found its interpreted as a namespace name. The <i>-ns</i> option can be used to force interpretation of all provided arguments as namespace names. Procedures must be defined prior to registering them for tracing through the <b>trace</b> <b>add</b> command. Any procedure or namespace names/patterns that don't match any existing procedures will be silently ignored.</dd> 
<dt><b>${log}::trace</b> <b>remove</b> <i>procName</i> ?...?</dt> 
 
<dt><b>${log}::trace</b> <b>remove</b> ?-ns? <i>nsName</i> ?...?</dt> 
<dd>This command unregisters one or more procedures so that they will no longer have trace logging performed, with the same matching rules as that of the <b>trace</b> <b>add</b> command.</dd>
</dl> <h2>IMPLEMENTATION</h2>
<p>The logger package is implemented in such a way as to optimize (for Tcl 8.4 and newer) log procedures which are disabled. They are aliased to a proc which has no body, which is compiled to a no op in bytecode. This should make the peformance hit minimal. If you really want to pull out all the stops, you can replace the ${log} token in your code with the actual namespace and command (${log}::warn becomes ::logger::tree::myservice::warn), so that no variable lookup is done. This puts the performance of disabled logger commands very close to no logging at all.</p>
<p>The &quot;object orientation&quot; is done through a hierarchy of namespaces. Using an actual object oriented system would probably be a better way of doing things, or at least provide for a cleaner implementation.</p>
<p>The service &quot;object orientation&quot; is done with namespaces.</p> <h2>LOGPROCS AND CALLSTACK</h2>
<p>The logger package takes extra care to keep the logproc out of the call stack. This enables logprocs to execute code in the callers scope by using uplevel or linking to local variables by using upvar. This may fire traces with all usual side effects.</p> <pre>     # Print caller and current vars in the calling proc
     proc log_local_var {txt} {
          set caller [info level -1]
          set vars [uplevel 1 info vars]
          foreach var [lsort $vars] {
             if {[uplevel 1 [list array exists $var]] == 1} {
             	lappend val $var &lt;Array&gt;
             } else {
             	lappend val $var [uplevel 1 [list set $var]]
             }
          }
          puts &quot;$txt&quot;
          puts &quot;Caller: $caller&quot;
          puts &quot;Variables in callers scope:&quot;
          foreach {var value} $val {
          	puts &quot;$var = $value&quot;
          }
     }
     # install as logproc
     ${log}::logproc debug log_local_var
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>logger</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>log, log level, logger, service</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
