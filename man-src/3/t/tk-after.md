---
title: "Tk::after(3)"
name: "tk-after"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-after/"
description: "Tk::after – Execute a command after a time delay"
---

<p>Tk::after – Execute a command after a time delay</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;after(ms)
$id = $widget-&gt;after(ms?,callback?)
$id = $widget-&gt;repeat(ms?,callback?)
$widget-&gt;afterCancel($id)
$id = $widget-&gt;afterIdle(callback)</code></pre><p>$widget-&gt;afterInfo?($id)?</p><pre><code>$id-&gt;time(?delay?)</code></pre><h2>DESCRIPTION</h2>
<p>This method is used to delay execution of the program or to execute a callback in background sometime in the future.</p>
<p>In perl/Tk <i>$widget</i><i></i>-&gt;<b>after</b> is implemented via the class &quot;Tk::After&quot;, and callbacks are associated with <i></i><i>$widget</i><i></i>, and are automatically cancelled when the widget is destroyed. An almost identical interface, but without automatic cancel, and without repeat is provided via Tk::after method.</p> <h3>Internal Details</h3>
<p>The internal Tk::After class has the following synopsis:</p>

<pre>  $id = Tk::After-&gt;new($widget, tid, $time, 'once',   callback);
  $id = Tk::After-&gt;new($widget, tid, $time, 'repeat', callback);
  $id-&gt;cancel;
  $id-&gt;time(?delay?);
</pre>
<p>$id is a Tk::After object, an array of 5 elements:</p>
<p><i>$widget</i><i></i> is the parent widget reference.</p>
<p><i>tid</i> is the internal timer id, a unique string.</p>
<p><i>$time</i><i></i> is the string 'idle', representing an idle queue timer, or a integer millisecond value.</p>
<p><i>once</i> or <i>repeat</i> specifies whether the timer is a one-time <b>after</b> event, or a repeating <b>repeat</b> event.</p>
<p><i>callback</i> specifies a Perl/Tk Tk::Callback object.</p> <h2>Changing a <b>repeat</b> timer interval</h2>
<p>It's possible to change a <b>repeat</b> timer's delay value, or even cancel any timer, using the <b>time</b> method. If <i>delay</i> is specified and non-zero, a new timer delay is established. If <i>delay</i> is zero the timer event is canceled just as if <i>$id</i><i></i>-&gt;<b>cancel</b> were invoked. In all cases the current millisecond timer delay is returned.</p>
<p>Note: the new timer delay will take effect on the <i>subsequent</i> timer event - this command will not cancel the pending timer event and re-issue it with the new delay time.</p> <h2>The <b>after()</b> method has several forms as follows:</h2>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>after</b>(<i>ms</i>)</dt> 
<dd>The value <i>ms</i> must be an integer giving a time in milliseconds. The command sleeps for <i>ms</i> milliseconds and then returns. While the command is sleeping the application does not respond to events.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>after</b>(<i>ms</i>,<i>callback</i>)</dt> 
<dd>In this form the command returns immediately, but it arranges for <i>callback</i> be executed <i>ms</i> milliseconds later as an event handler. The callback will be executed exactly once, at the given time. The command will be executed in context of <i>$widget</i><i></i>. If an error occurs while executing the delayed command then the Tk::Error mechanism is used to report the error. The <b>after</b> command returns an identifier (an object in the perl/Tk case) that can be used to cancel the delayed command using <b>afterCancel</b>.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>repeat</b>(<i>ms</i>,<i>callback</i>)</dt> 
<dd>In this form the command returns immediately, but it arranges for <i>callback</i> be executed <i>ms</i> milliseconds later as an event handler. After <i>callback</i> has executed it is re-scheduled, to be executed in a futher <i>ms</i>, and so on until it is cancelled.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>afterCancel</b>(<i></i><i>$id</i><i></i>)</dt> 
 
<dt><i>$id</i><i></i>-&gt;<b>cancel</b></dt> 
<dd>Cancels the execution of a delayed command that was previously scheduled. <i>$id</i><i></i> indicates which command should be canceled; it must have been the return value from a previous <b>after</b> command. If the command given by <i></i><i>$id</i><i></i> has already been executed (and is not scheduled to be executed again) then <b>afterCancel</b> has no effect.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>afterCancel</b>(<i>callback</i>)</dt> 
<dd><i>This form is not robust in perl/Tk - its use is deprecated.</i> This command should also cancel the execution of a delayed command. The <i>callback</i> argument is compared with pending callbacks, if a match is found, that callback is cancelled and will never be executed; if no such callback is currently pending then the <b>afterCancel</b> has no effect.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>afterIdle</b>(<i>callback</i>)</dt> 
<dd>Arranges for <i>callback</i> to be evaluated later as an idle callback. The script will be run exactly once, the next time the event loop is entered and there are no events to process. The command returns an identifier that can be used to cancel the delayed command using <b>afterCancel</b>. If an error occurs while executing the script then the Tk::Error mechanism is used to report the error.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>afterInfo</b>?(<i></i><i>$id</i><i></i>)?</dt> 
<dd>This command returns information about existing event handlers. If no <i>$id</i><i></i> argument is supplied, the command returns a list of the identifiers for all existing event handlers created by the <b>after</b> and <b>repeat</b> commands for <i></i><i>$widget</i><i></i>. If <i></i><i>$id</i><i></i> is supplied, it specifies an existing handler; <i></i><i>$id</i><i></i> must have been the return value from some previous call to <b>after</b> or <b>repeat</b> and it must not have triggered yet or been cancelled. In this case the command returns a list with three elements. The first element of the list is the callback associated with <i></i><i>$id</i><i></i>, the second element is either <b>idle</b> or the <i>integer</i> timer millisecond value to indicate what kind of event handler it is, and the third is a string <i>once</i> or <i>repeat</i> to differentiate an <b>after</b> from a <b>repeat</b> event.</dd>
</dl>
<p>The <b>after</b>(<i>ms</i>) and <b>afterIdle</b> forms of the command assume that the application is event driven: the delayed commands will not be executed unless the application enters the event loop. In applications that are not normally event-driven, the event loop can be entered with the <b>vwait</b> and <b>update</b> commands.</p> <h2>SEE ALSO</h2>
<p>Tk::Error Tk::callbacks</p> <h2>KEYWORDS</h2>
<p>cancel, delay, idle callback, sleep, time</p>
