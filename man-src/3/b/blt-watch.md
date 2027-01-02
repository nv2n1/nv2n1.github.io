---
title: "blt::watch(3)"
name: "blt-watch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-watch/"
description: "watch – call Tcl procedures before and after each command"
---

<p>watch – call Tcl procedures before and after each command</p> <h2>SYNOPSIS</h2>
<p>watch create watchName ?options?</p><p>watch activate watchName</p><p>watch deactivate watchName</p><p>watch delete watchName</p><p>watch configure watchName ?options</p><p>watch info watchName</p><p>watch names</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>watch</b> command arranges for Tcl procedures to be invoked before and after the execution of each Tcl command.</p> <h2>INTRODUCTION</h2>
<p>When an error occurs in Tcl, the global variable <i>errorInfo</i> will contain a stack-trace of the active procedures when the error occured. Sometimes, however, the stack trace is insufficient. You may need to know exactly where in the program's execution the error occured. In cases like this, a more general tracing facility would be useful.</p>
<p>The <b>watch</b> command lets you designate Tcl procedures to be invoked before and after the execution of each Tcl command. This means you can display the command line and its results for each command as it executes. Another use is to profile your Tcl commands. You can profile any Tcl command (like <b>if</b> and <b>set</b>), not just Tcl procedures.</p> <h2>EXAMPLE</h2>
<p>The following example use <b>watch</b> to trace Tcl commands (printing to standard error) both before and after they are executed.</p> <pre>
proc preCmd { level command argv } {
    set name [lindex $argv 0]
    puts stderr &quot;$level $name =&gt; $command&quot;
}
proc postCmd { level command argv retcode results } {
    set name [lindex $argv 0]
    puts stderr &quot;$level $name =&gt; $argv0= ($retcode) $results&quot;
}
watch create trace \
	-postcmd postCmd -precmd preCmd</pre>  <h2>OPERATIONS</h2>
<p>The following operations are available for the <b>watch</b> command:</p>
<dl> 
<dt><b>watch activate </b><i>watchName</i></dt> 
<dd>Activates the watch, causing Tcl commands the be traced to the maximum depth selected.</dd> 
<dt><b>watch create </b><i>watchName</i> ?<i>options</i>?...</dt> 
<dd>Creates a new watch <i>watchName</i>. It's an error if another watch <i>watchName</i> already exists and an error message will be returned. <i>Options</i> may have any of the values accepted by the <b>watch configure</b> command. This command returns the empty string.</dd> 
<dt><b>watch configure </b><i>watchName</i> ?<i>options...</i>?</dt> 
<dd>Queries or modifies the configuration options of the watch <i>watchName</i>. <i>WatchName</i> is the name of a watch. <i>Options</i> may have any of the following values:</dd>
</dl> <dl> 
<dt><b>-active </b><i>boolean</i></dt> 
<dd>Specifies if the watch is active. By default, watches are active when created.</dd> 
<dt><b>-postcmd </b><i>string</i></dt> 
<dd>Specifies a Tcl procedure to be called immediately after each Tcl command. <i>String</i> is name of a Tcl procedure and any extra arguments to be passed to it. Before <i>string</i> is invoked, five more arguments are appended: 1) the current level 2) the current command line 3) a list containing the command after substitutions and split into words 4) the return code of the command, and 5) the results of the command. The return status of the postcmd procedure is always ignored.</dd> 
<dt><b>-precmd </b><i>string</i></dt> 
<dd>Specifies a Tcl procedure to be called immediately before each Tcl command. <i>String</i> is name of a Tcl procedure and any extra arguments to be passed to it. Before <i>string</i> is invoked, three arguments are appended: 1) the current level 2) the current command line, and 3) a list containing the command after substitutions and split into words. The return status of the <b>-precmd</b> procedure is always ignored.</dd> 
<dt><b>-maxlevel </b><i>number</i></dt> 
<dd>Specifies the maximum evaluation depth to watch Tcl commands. The default maximum level is 10000.</dd>
</dl> <dl> 
<dt><b>watch deactivate </b><i>watchName</i></dt> 
<dd>Deactivates the watch. The <b>-precmd</b> and <b>-postcmd</b> procedures will no longer be invoked.</dd> 
<dt><b>watch info </b><i>watchName</i></dt> 
<dd>Returns the configuration information associated with the watch <i>watchName</i>. <i>WatchName</i> is the name of a watch.</dd> 
<dt><b>watch names</b> ?<i>state</i>?</dt> 
<dd>Lists the names of the watches for a given state. <i>State</i> may be one of the following: <b>active</b>, <b>idle</b>, or <b>ignore</b>. If a <i>state</i> argument isn't specified, <br/> all watches are listed.</dd>
</dl> <h2>KEYWORDS</h2>
<p>debug, profile</p>
