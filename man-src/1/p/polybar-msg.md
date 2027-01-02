---
title: "polybar-msg(1)"
name: "polybar-msg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polybar-msg/"
description: "polybar-msg – Send IPC messages to polybar"
---

<p>polybar-msg – Send IPC messages to polybar</p> <h2>SYNOPSIS</h2>
<pre><code>polybar-msg [OPTIONS] action action-string
polybar-msg [OPTIONS] action module action [data]
polybar-msg [OPTIONS] cmd command</code></pre><h2>DESCRIPTION</h2>
<p>Polybar allows external control through <i>actions</i> and <i>commands</i>. Actions control individual modules and commands control the bar itself.</p>
<p>The full IPC documentation is linked at the end of this document.</p>
<p>The available actions depend on the target module. For actions, the payload is either a single action string or the module name, the action name, and the optional data string specified separately.</p>
<p>In order for <b>polybar-msg</b> being able to send a message to a running <b>polybar</b> process, the bar must have IPC enabled and both <b>polybar-msg</b> and <b>polybar</b> must run under the same user.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help text and exit</dd>
</dl><dl> 
<dt><b>-p PID</b></dt> 
<dd>Send message only to <b>polybar</b> process running under the given process ID. If not specified, the message is sent to all running <b>polybar</b> processes.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b>polybar-msg</b> <b>cmd</b> <i>quit</i></dt> 
<dd>Terminate all running <b>polybar</b> instances.</dd>
</dl><p><b>polybar-msg</b> <b>action</b> <i>mymodule</i> <i>module_hide</i></p> <dl> 
<dt><b>polybar-msg</b> <b>action</b> &quot;<i>#mymodule.module_hide</i>&quot;</dt> 
<dd>Hide the module named <i>mymodule</i>. The first variant specifies the module and action names separately, the second uses an action string.</dd>
</dl><h2>AUTHORS</h2>
<pre>Polybar was created by Michael Carlberg and is currently maintained by Patrick Ziegler.
Contributors can be listed on GitHub.</pre>
 <h2>REPORTING BUGS</h2>
<p>Report issues on GitHub &lt;&lt;https://github.com/polybar/polybar&gt;&gt;</p> <h2>SEE ALSO</h2>
<p><b>polybar</b>(1), <b>polybar</b>(5)</p>
<pre>IPC documentation: &lt;&lt;https://polybar.rtfd.org/en/stable/user/ipc.html&gt;&gt;</pre>
 <h2>Copyright</h2>
<p>2016-2026, Michael Carlberg &amp; contributors</p>
