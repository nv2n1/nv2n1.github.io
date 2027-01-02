---
title: "makoctl(1)"
name: "makoctl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makoctl/"
description: "makoctl – controls the mako(1) daemon"
---

<p>makoctl – controls the <b>mako</b>(1) daemon</p> <h2>SYNOPSIS</h2>
<pre><code>makoctl [cmd] [options...]</code></pre><h2>DESCRIPTION</h2>
<p>Sends IPC commands to the running mako daemon via dbus.</p> <h2>COMMANDS</h2>
<p><b>dismiss</b> [-a|--all] [-g|--group] [-n &lt;id&gt;]</p>
<p>Dismisses a notification.</p><p>Options:</p>
<p><b>-a, --all</b></p>
<p>Dismiss all notifications.</p>
<p><b>-g, --group</b></p>
<p>Dismiss the first notification group.</p>
<p><b>-h, --no-history</b></p>
<p>Dismiss the current notification without adding it to history.</p>
<p><b>-n</b> &lt;id&gt;</p>
<p>Dismiss the notification with the given id. Defaults to the first notification.</p> <p><b>restore</b></p>
<p>Restores the most recently expired notification from the history buffer.</p>
<p><b>invoke</b> [-n &lt;id&gt;] [action]</p>
<p>Invokes an action on a notification. If <i>action</i> is not specified, invokes the default action. Action names can be discovered using `makoctl list`.</p><p>Options:</p>
<p><b>-n</b> &lt;id&gt;</p>
<p>Invoke the action on the notification with the given id. Defaults to the first notification.</p> <p><b>menu</b> [-n &lt;id&gt;] &lt;program&gt; [argument...]</p>
<p>Use a program to select an action on a notification. The list of actions are joined on newlines and passed to <i>program</i>. The program should write the selected action to stdout. If an action is given, this action will be invoked.</p><p>If no action is found, or no action is selected, <i>makoctl</i> will return non-zero.</p>
<p>Options:</p>
<p><b>-n</b> &lt;id&gt;</p>
<p>List the actions of the notification with the given id. Defaults to the first notification.</p>
<p>Examples:</p>
 <pre>makoctl menu -- wmenu -p 'Select Action: '
makoctl menu -n 12345 -- wofi -d -p 'Choose Action: '</pre> <p><b>list</b></p>
<p>Retrieve a list of current notifications.</p><p>Options:</p>
<p><b>-j</b></p>
<p>Use JSON output.</p> <p><b>history</b></p>
<p>Retrieve a list of dismissed notifications.</p><p>Options:</p>
<p><b>-j</b></p>
<p>Use JSON output.</p> <p><b>reload</b></p>
<p>Reloads the configuration file.</p>
<p><b>mode</b> <br/> <b>mode</b> -s &lt;mode&gt;... <br/> <b>mode</b> [-a mode]... [-r mode]... [-t mode]... + <br/> When run without any option, retrieves a list of current modes.</p>

<p>When run with the <i>-s</i> option, replaces the current modes with the provided list.</p><p>When run with the <i>-a</i> or <i>-r</i> options, adds or removes the provided mode from the current modes.</p>
<p>When run with the <i>-t</i> option, toggle the mode by removing it when present and otherwise adding it.</p>
<p>See the <i>MODES</i> section in <b></b>mako<b></b>(5) for more information about modes.</p> <p><b>help, -h, --help</b></p>
<p>Show help message and quit.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about mako development, see https://github.com/emersion/mako.</p> <h2>SEE ALSO</h2>
<p><b>mako</b>(1)</p>
