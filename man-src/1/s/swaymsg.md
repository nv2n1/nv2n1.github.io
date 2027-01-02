---
title: "swaymsg(1)"
name: "swaymsg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaymsg/"
description: "swaymsg – Send messages to a running instance of sway over the IPC socket."
---

<p>swaymsg – Send messages to a running instance of sway over the IPC socket.</p> <h2>SYNOPSIS</h2>
<pre><code>swaymsg [options...] [message]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-m, --monitor</b></p>
<p>Monitor for responses until killed instead of exiting after the first response. This can only be used with the IPC message type <i>subscribe</i>. If there is a malformed response or an invalid event type was requested, swaymsg will stop monitoring and exit.</p>
<p><b>-p, --pretty</b></p>
<p>Use pretty output even when not using a tty. Not available for all message types.</p>
<p><b>-q, --quiet</b></p>
<p>Sends the IPC message but does not print the response from sway.</p>
<p><b>-r, --raw</b></p>
<p>Use raw JSON output even if using a tty.</p>
<p><b>-s, --socket</b> &lt;path&gt;</p>
<p>Use the specified socket path. Otherwise, swaymsg will ask sway where the socket is (which is the value of $SWAYSOCK, then of $I3SOCK).</p>
<p><b>-t, --type</b> &lt;type&gt;</p>
<p>Specify the type of IPC message. See below.</p>
<p><b>-v, --version</b></p>
<p>Print the version (of swaymsg) and quit.</p> <h2>IPC MESSAGE TYPES</h2>
<p><b>&lt;command&gt;</b></p>
<p>The message is a sway command (the same commands you can bind to keybindings in your sway config file). It will be executed immediately.</p><p>See <b>sway</b>(5) for a list of commands.</p>
<p><i>swaymsg</i> can return pretty printed (standalone-default) or JSON-formatted (<b>--raw</b>) output. For detailed documentation on the returned JSON-data of each message type listed below,	refer to <b>sway-ipc</b>(7). The JSON-format can contain more information than the pretty print.</p>
<p>Tips:</p>
<ul> <li>Command expansion is performed twice: once by swaymsg, and again by sway. If you have quoted multi-word strings in your command, enclose the entire command in single-quotes. For example, use <i>swaymsg 'output &quot;Foobar Display&quot; enable'</i> instead of <i>swaymsg output &quot;Foobar Display&quot; enable</i>. Furthermore, note that comma separated options also count as multi-word strings, because commas can be used to execute commands on the same line.</li> <li>If you are providing a command that contains a leading hyphen (<i>-</i>), insert two hyphens (<i>--</i>) before the command to signal to swaymsg not to parse anything beyond that point as an option. For example, use <i>swaymsg -- mark --add test</i> instead of <i>swaymsg mark --add test</i>.</li>
</ul> <p><b>get_workspaces</b></p>
<p>Gets a list of workspaces and their status.</p>
<p><b>get_inputs</b></p>
<p>Gets a list of current inputs.</p>
<p><b>get_outputs</b></p>
<p>Gets a list of current outputs.</p>
<p><b>get_tree</b></p>
<p>Gets a JSON-encoded layout tree of all open windows, containers, outputs, workspaces, and so on.</p>
<p><b>get_seats</b></p>
<p>Gets a list of all seats, its properties and all assigned devices.</p>
<p><b>get_marks</b></p>
<p>Get a JSON-encoded list of marks.</p>
<p><b>get_bar_config</b></p>
<p>Get a JSON-encoded configuration for swaybar.</p>
<p><b>get_version</b></p>
<p>Get version information for the running instance of sway.</p>
<p><b>get_binding_modes</b></p>
<p>Gets a JSON-encoded list of currently configured binding modes.</p>
<p><b>get_binding_state</b></p>
<p>Gets JSON-encoded info about the current binding state.</p>
<p><b>get_config</b></p>
<p>Gets a copy of the current configuration. Doesn't expand includes.</p>
<p><b>send_tick</b></p>
<p>Sends a tick event to all subscribed clients.</p>
<p><b>subscribe</b></p>
<p>Subscribe to a list of event types. The argument for this type should be provided in the form of a valid JSON array. If any of the types are invalid or if a valid JSON array is not provided, this will result in a failure. For a list of valid event types and the data returned with them refer to <b>sway-ipc</b>(7).</p> <h2>RETURN CODES</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>swaymsg errors such as invalid syntax, unable to connect to the ipc socket or unable to parse sway's reply</p>
<p><b>2</b></p>
<p>Sway returned an error when processing the command (ex. invalid command, command failed, and invalid subscription request)</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>sway-bar</b>(5) <b>sway-input</b>(5) <b>sway-output</b>(5) <b>sway-ipc</b>(7)</p>
