---
title: "after(3)"
name: "after"
section: "3"
letter: "a"
url: "/docs/linux/man/3-after/"
description: "after – Execute a command after a time delay"
---

<p>after – Execute a command after a time delay</p> <h2>SYNOPSIS</h2>
<p>after ms</p><p>after ms ?script script script ...?</p><p>after cancel id</p><p>after cancel script script script ...</p><p>after idle ?script script script ...?</p><p>after info ?id?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command is used to delay execution of the program or to execute a command in background sometime in the future. It has several forms, depending on the first argument to the command:</p>
<dl> 
<dt><b>after </b><i>ms</i></dt> 
<dd><i>Ms</i> must be an integer giving a time in milliseconds. A negative number is treated as 0. The command sleeps for <i>ms</i> milliseconds and then returns. While the command is sleeping the application does not respond to events.</dd> 
<dt><b>after </b><i>ms </i>?<i>script script script ...</i>?</dt> 
<dd>In this form the command returns immediately, but it arranges for a Tcl command to be executed <i>ms</i> milliseconds later as an event handler. The command will be executed exactly once, at the given time. The delayed command is formed by concatenating all the <i>script</i> arguments in the same fashion as the <b>concat</b> command. The command will be executed at global level (outside the context of any Tcl procedure). If an error occurs while executing the delayed command then the background error will be reported by the command registered with <b>interp bgerror</b>. The <b>after</b> command returns an identifier that can be used to cancel the delayed command using <b>after cancel</b>. A <i>ms</i> value of 0 (or negative) queues the event immediately with priority over other event types (if not installed withn an event proc, which will wait for next round of events).</dd> 
<dt><b>after cancel </b><i>id</i></dt> 
<dd>Cancels the execution of a delayed command that was previously scheduled. <i>Id</i> indicates which command should be canceled; it must have been the return value from a previous <b>after</b> command. If the command given by <i>id</i> has already been executed then the <b>after cancel</b> command has no effect.</dd> 
<dt><b>after cancel </b><i>script script ...</i></dt> 
<dd>This command also cancels the execution of a delayed command. The <i>script</i> arguments are concatenated together with space separators (just as in the <b>concat</b> command). If there is a pending command that matches the string, it is canceled and will never be executed; if no such command is currently pending then the <b>after cancel</b> command has no effect.</dd> 
<dt><b>after idle </b><i>script </i>?<i>script script ...</i>?</dt> 
<dd>Concatenates the <i>script</i> arguments together with space separators (just as in the <b>concat</b> command), and arranges for the resulting script to be evaluated later as an idle callback. The script will be run exactly once, the next time the event loop is entered and there are no events to process. The command returns an identifier that can be used to cancel the delayed command using <b>after cancel</b>. If an error occurs while executing the script then the background error will be reported by the command registered with <b>interp bgerror</b>.</dd> 
<dt><b>after info </b>?<i>id</i>?</dt> 
<dd>This command returns information about existing event handlers. If no <i>id</i> argument is supplied, the command returns a list of the identifiers for all existing event handlers created by the <b>after</b> command for this interpreter. If <i>id</i> is supplied, it specifies an existing handler; <i>id</i> must have been the return value from some previous call to <b>after</b> and it must not have triggered yet or been canceled. In this case the command returns a list with two elements. The first element of the list is the script associated with <i>id</i>, and the second element is either <b>idle</b> or <b>timer</b> to indicate what kind of event handler it is.</dd>
</dl>
<p>The <b>after </b><i>ms</i> and <b>after idle</b> forms of the command assume that the application is event driven: the delayed commands will not be executed unless the application enters the event loop. In applications that are not normally event-driven, such as <b>tclsh</b>, the event loop can be entered with the <b>vwait</b> and <b>update</b> commands.</p> <h2>EXAMPLES</h2>
<p>This defines a command to make Tcl do nothing at all for <i>N</i> seconds:</p>
 <pre>proc sleep {N} {
    <b>after</b> [expr {int($N * 1000)}]
}</pre> <p>This arranges for the command <i>wake_up</i> to be run in eight hours (providing the event loop is active at that time):</p>
 <pre><b>after</b> [expr {1000 * 60 * 60 * 8}] wake_up</pre> <p>The following command can be used to do long-running calculations (as represented here by <i>::my_calc::one_step</i>, which is assumed to return a boolean indicating whether another step should be performed) in a step-by-step fashion, though the calculation itself needs to be arranged so it can work step-wise. This technique is extra careful to ensure that the event loop is not starved by the rescheduling of processing steps (arranging for the next step to be done using an already-triggered timer event only when the event queue has been drained) and is useful when you want to ensure that a Tk GUI remains responsive during a slow task.</p>
 <pre>proc doOneStep {} {
    if {[::my_calc::one_step]} {
        <b>after idle</b> [list <b>after</b> 0 doOneStep]
    }
}
doOneStep</pre> <h2>SEE ALSO</h2>
<p>concat(3tcl), interp(3tcl), update(3tcl), vwait(3tcl)</p> <h2>KEYWORDS</h2>
<p>cancel, delay, idle callback, sleep, time</p>
