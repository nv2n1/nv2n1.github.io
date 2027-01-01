---
title: "cron(3)"
name: "cron"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cron/"
description: "cron – Tool for automating the period callback of commands"
---

<p>cron – Tool for automating the period callback of commands</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require cron ?2.2?</p><p>::cron::at ?processname? timecode command</p><p>::cron::cancel processname</p><p>::cron::every processname frequency command</p><p>::cron::in ?processname? timecode command</p><p>::cron::object_coroutine object coroutine ?info?</p><p>::cron::sleep milliseconds</p><p>::cron::task delete process</p><p>::cron::task exists process</p><p>::cron::task info process</p><p>::cron::task set process field value ?field...? ?value...?</p><p>::cron::wake ?who?</p><p>::cron::clock_step milliseconds</p><p>::cron::clock_delay milliseconds</p><p>::cron::clock_sleep seconds ?offset?</p><p>::cron::clock_set newtime</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>cron</b> package provides a Pure-tcl set of tools to allow programs to schedule tasks to occur at regular intervals. Rather than force each task to issue it's own call to the event loop, the cron system mimics the cron utility in Unix: on task periodically checks to see if something is to be done, and issues all commands for a given time step at once.</p>
<p>Changes in version 2.0</p>
<p>While cron was originally designed to handle time scales &gt; 1 second, the latest version's internal understand time granularity down to the millisecond, making it easier to integrate with other timed events. Version 2.0 also understands how to properly integrate coroutines and objects. It also adds a facility for an external (or script driven) clock. Note that vwait style events won't work very well with an external clock.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::cron::at</b> <i>?processname?</i> <i>timecode</i> <i>command</i></dt> 
<dd>This command registers a <i>command</i> to be called at the time specified by <i>timecode</i>. If <i>timecode</i> is expressed as an integer, the timecode is assumed to be in unixtime. All other inputs will be interpreted by <b>clock scan</b> and converted to unix time. This task can be modified by subsequent calls to this package's commands by referencing <i>processname</i>. If <i>processname</i> exists, it will be replaced. If <i>processname</i> is not given, one is generated and returned by the command.</dd>
</dl> <pre>::cron::at start_coffee {Tomorrow at 9:00am}  {remote::exec::coffeepot power on}
::cron::at shutdown_coffee {Tomorrow at 12:00pm}  {remote::exec::coffeepot power off}
</pre> <dl> 
<dt><b>::cron::cancel</b> <i>processname</i></dt> 
<dd>This command unregisters the process <i>processname</i> and cancels any pending commands. Note: processname can be a process created by either <b>::cron::at</b> or <b>::cron::every</b>.</dd>
</dl> <pre>::cron::cancel check_mail
</pre> <dl> 
<dt><b>::cron::every</b> <i>processname</i> <i>frequency</i> <i>command</i></dt> 
<dd>This command registers a <i>command</i> to be called at the interval of <i>frequency</i>. <i>frequency</i> is given in seconds. This task can be modified by subsequent calls to this package's commands by referencing <i>processname</i>. If <i>processname</i> exists, it will be replaced.</dd>
</dl> <pre>::cron::every check_mail 900  ::imap_client::check_mail
::cron::every backup_db  3600 {::backup_procedure ::mydb}
</pre> <dl> 
<dt><b>::cron::in</b> <i>?processname?</i> <i>timecode</i> <i>command</i></dt> 
<dd>This command registers a <i>command</i> to be called after a delay of time specified by <i>timecode</i>. <i>timecode</i> is expressed as an seconds. This task can be modified by subsequent calls to this package's commands by referencing <i>processname</i>. If <i>processname</i> exists, it will be replaced. If <i>processname</i> is not given, one is generated and returned by the command.</dd> 
<dt><b>::cron::object_coroutine</b> <i>object</i> <i>coroutine</i> <i>?info?</i></dt> 
<dd>This command registers a <i>coroutine</i>, associated with <i>object</i> to be called given the parameters of <i>info</i>. If now parameters are given, the coroutine is assumed to be an idle task which will self-terminate. <i>info</i> can be given in any form compadible with <b>::cron::task set</b></dd> 
<dt><b>::cron::sleep</b> <i>milliseconds</i></dt> 
<dd>When run within a coroutine, this command will register the coroutine for a callback at the appointed time, and immediately yield. <p>If the ::cron::time variable is &gt; 0 this command will advance the internal time, 100ms at a time.</p> <p>In all other cases this command will generate a fictious variable, generate an after call, and vwait the variable:</p> </dd>
</dl> <pre>set eventid [incr ::cron::eventcount]
set var ::cron::event_#$eventid
set $var 0
::after $ms &quot;set $var 1&quot;
::vwait $var
::unset $var
</pre> <p>Usage:</p> <pre>::cron::sleep 250
</pre> <dl> 
<dt><b>::cron::task delete</b> <i>process</i></dt> 
<dd>Delete the process specified the <i>process</i></dd> 
<dt><b>::cron::task exists</b> <i>process</i></dt> 
<dd>Returns true if <i>process</i> is registered with cron.</dd> 
<dt><b>::cron::task info</b> <i>process</i></dt> 
<dd>Returns a dict describing <i>process</i>. See <b>::cron::task set</b> for a description of the options.</dd> 
<dt><b>::cron::task set</b> <i>process</i> <i>field</i> <i>value</i> <i>?field...?</i> <i>?value...?</i></dt> 
<dd> <p>If <i>process</i> does not exist, it is created. Options Include:</p> </dd>
</dl> <dl> 
<dt><b>command</b></dt> 
<dd>If <b>coroutine</b> is black, a global command which implements this process. If <b>coroutine</b> is not black, the command to invoke to create or recreate the coroutine.</dd> 
<dt><b>coroutine</b></dt> 
<dd>The name of the coroutine (if any) which implements this process.</dd> 
<dt><b>frequency</b></dt> 
<dd>If -1, this process is terminated after the next event. If 0 this process should be called during every idle event. If positive, this process should generate events periodically. The frequency is an integer number of milliseconds between events.</dd> 
<dt><b>object</b></dt> 
<dd>The object associated with this process or coroutine.</dd> 
<dt><b>scheduled</b></dt> 
<dd>If non-zero, the absolute time from the epoch (in milliseconds) that this process will trigger an event. If zero, and the <b>frequency</b> is also zero, this process is called every idle loop.</dd> 
<dt><b>running</b></dt> 
<dd>A boolean flag. If true it indicates the process never returned or yielded during the event loop, and will not be called again until it does so.</dd>
</dl> <dl> 
<dt><b>::cron::wake</b> <i>?who?</i></dt> 
<dd>Wake up cron, and arrange for its event loop to be run during the next Idle cycle.</dd>
</dl> <pre>::cron::wake {I just did something important}
</pre> <p>Several utility commands are provided that are used internally within cron and for testing cron, but may or may not be useful in the general cases.</p>
<dl> 
<dt><b>::cron::clock_step</b> <i>milliseconds</i></dt> 
<dd> <p>Return a clock time absolute to the epoch which falls on the next border between one second and the next for the value of <i>milliseconds</i></p> </dd> 
<dt><b>::cron::clock_delay</b> <i>milliseconds</i></dt> 
<dd> <p>Return a clock time absolute to the epoch which falls on the next border between one second and the next <i>milliseconds</i> in the future.</p> </dd> 
<dt><b>::cron::clock_sleep</b> <i>seconds</i> <i>?offset?</i></dt> 
<dd> <p>Return a clock time absolute to the epoch which falls exactly <i>seconds</i> in the future. If offset is given it may be positive or negative, and will shift the final time to before or after the second would flip.</p> </dd> 
<dt><b>::cron::clock_set</b> <i>newtime</i></dt> 
<dd> <p>Sets the internal clock for cron. This command will advance the time in 100ms increment, triggering events, until the internal time catches up with <i>newtime</i>.</p> <p><i>newtime</i> is expressed in absolute milliseconds since the beginning of the epoch.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>odie</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>cron, odie</p> <h2>CATEGORY</h2>
<p>System</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2016-2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
